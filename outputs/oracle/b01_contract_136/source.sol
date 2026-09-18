pragma solidity ^0.4.21;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Vault {
    using SafeMath for *;
    address public owner;
    address constant public ETH = 0x0;
    mapping (address => bool) public isERC777;
    mapping (address => mapping (address => bool)) private approved;
    mapping (address => mapping (address => uint)) private balances;
    mapping (address => uint) private accounted;
    mapping (address => bool) private spenders;
    address private latest;
    event Deposited(address indexed user, address token, uint amount);
    event Withdrawn(address indexed user, address token, uint amount);
    event Approved(address indexed user, address indexed spender);
    event Unapproved(address indexed user, address indexed spender);
    event AddedSpender(address indexed spender);
    event RemovedSpender(address indexed spender);
    modifier onlyOwner {
        require(isOwner(msg.sender));
        _;
    }
    modifier onlySpender {
        require(spenders[msg.sender]);
        _;
    }
    modifier onlyApproved(address user) {
        require(approved[user][msg.sender]);
        _;
    }

    function tokensReceived(address, address from, address, uint amount, bytes, bytes) public {
        if (!isERC777[msg.sender]) {
            isERC777[msg.sender] = true;
        }

        depositFor(from, msg.sender, amount);
    }
    function setERC777(address token) public onlyOwner {
        isERC777[token] = true;
    }
    function isOwner(address _address) public view returns (bool) {
        return owner == _address;
    }
    function withdrawOverflow(address token) public onlyOwner {
        withdrawTo(msg.sender, token, overflow(token));
    }
    function deposit(address token, uint amount) external payable {
        require(token == ETH || msg.value == 0);

        uint value = amount;
        if (token == ETH) {
            value = msg.value;
        } else {
            require(ERC20(token).transferFrom(msg.sender, address(this), value));
        }

        depositFor(msg.sender, token, value);
    }
    function latestSpender() external view returns (address) {
        return latest;
    }
    function removeSpender(address spender) external onlyOwner {
        spenders[spender] = false;
        emit RemovedSpender(spender);
    }
    function unsetERC777(address token) public onlyOwner {
        isERC777[token] = false;
    }
    function isSpender(address spender) external view returns (bool) {
        return spenders[spender];
    }
    function isApproved(address user, address spender) external view returns (bool) {
        return approved[user][spender];
    }
    function tokenFallback(address from, uint value, bytes) public {
        depositFor(from, msg.sender, value);
    }
    function approve(address spender) external {
        require(spenders[spender]);
        approved[msg.sender][spender] = true;
        emit Approved(msg.sender, spender);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != 0x0);
        spenders[spender] = true;
        latest = spender;
        emit AddedSpender(spender);
    }
    function transfer(address token, address from, address to, uint amount) external onlySpender onlyApproved(from) {

        require(amount > 0);
        balances[token][from] = balances[token][from].sub(amount);
        balances[token][to] = balances[token][to].add(amount);
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        owner = _newOwner;
    }
    function withdraw(address token, uint amount) external {
        require(balanceOf(token, msg.sender) >= amount);

        balances[token][msg.sender] = balances[token][msg.sender].sub(amount);
        accounted[token] = accounted[token].sub(amount);

        withdrawTo(msg.sender, token, amount);

        emit Withdrawn(msg.sender, token, amount);
    }
    function balanceOf(address token, address user) public view returns (uint) {
        return balances[token][user];
    }
    function unapprove(address spender) external {
        approved[msg.sender][spender] = false;
        emit Unapproved(msg.sender, spender);
    }
}
