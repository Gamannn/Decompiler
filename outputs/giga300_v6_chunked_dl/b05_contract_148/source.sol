pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {
    function totalSupply() public view returns (uint256);

    function balanceOf(address _owner) public view returns (uint256);

    function transfer(address _to, uint256 _value) public returns (bool);

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool);

    function approve(address _spender, uint256 _value) public returns (bool);

    function allowance(address _owner, address _spender) public view returns (uint256);

    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract PaymentProcessor {
    using SafeMath for uint256;
    address public owner;
    address public feeAccount;
    uint256 public inactivityReleasePeriod;
    mapping (address => mapping (address => uint256)) public tokens;
    mapping (address => uint256) public lastActiveTransaction;
    mapping (address => bool) public admins;
    mapping (address => bool) public admins;
    mapping (address => bool) public hardWithdrawRequested;
    mapping (bytes32 => uint256) public orderFills;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address token, address user, uint amount, uint balance);
    event Withdrawal(address token, address user, uint amount, uint balance);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyAdmins() {
        require(msg.sender == owner || admins[msg.sender]);
        _;
    }

    function adminWithdraw(
        address token,
        uint value,
        address to,
        uint fee,
        uint8 v,
        bytes32 r,
        bytes32 s,
        uint nonce
    ) public onlyAdmins returns (bool success) {
        require(value <= tokens[token][to]);

        bytes32 hash = keccak256(abi.encodePacked(this, token, to, value, fee, nonce));
        require(!hardWithdrawRequested[hash]);
        hardWithdrawRequested[hash] = true;

        if (token == address(0)) {
            require(to.send(value));

            tokens[token][feeAccount] = tokens[token][feeAccount].add(fee);
            tokens[token][owner] = tokens[token][owner].add(value);
        } else {
            require(Token(token).transfer(to, value));

            tokens[token][feeAccount] = tokens[token][feeAccount].sub(fee);
            tokens[token][owner] = tokens[token][owner].sub(value);
        }

        lastActiveTransaction[to] = block.number;

        emit Withdrawal(token, to, value, tokens[token][to]);
        return true;
    }
    function sendPayment(
        uint256[4] calldata amounts,
        address[3] calldata addresses,
        uint8 v,
        bytes32 r,
        bytes32 s
    ) external onlyAdmins returns (bool success) {
        require(block.number >= amounts[0]);

        bytes32 hash = keccak256(abi.encodePacked("Settled Message:\n32", addresses[0], addresses[1], addresses[2]));
        require(ecrecover(hash, v, r, s) == addresses[0]);

        require(tokens[addresses[1]][hash] < amounts[1]);
        require(amounts[1] <= tokens[addresses[2]][hash]);
        uint256 value = amounts[1].sub(tokens[addresses[1]][hash]).add(tokens[addresses[2]][hash]);
        tokens[addresses[1]][hash] = tokens[addresses[1]][hash].add(amounts[1]);
        tokens[addresses[2]][hash] = tokens[addresses[2]][hash].sub(amounts[1]);
        tokens[feeAccount][hash] = tokens[feeAccount][hash].add(value.mul(1).div(100));
        emit Withdrawal(addresses[0], addresses[1], amounts[1], tokens[addresses[1]][hash]);
        lastActiveTransaction[addresses[0]] = block.number;
    }
    function depositToken(address token, uint amount) external {
        depositFor(token, msg.sender, amount);
    }
    function depositFor(address token, address user, uint amount) internal {
        tokens[token][user] = tokens[token][user].add(amount);
        lastActiveTransaction[user] = block.number;
        require(Token(token).transferFrom(user, this, amount));
        emit Deposit(token, user, amount, tokens[token][user]);
    }
    function withdrawn(bytes32 _orderHash) public view returns (bool) {
        return hardWithdrawRequested[_orderHash];
    }
    function setFeeAccount(address _feeAccount) public onlyOwner {
        feeAccount = _feeAccount;
    }
    function setAdmin(address _admin, bool _isAdmin) public onlyOwner {
        admins[_admin] = _isAdmin;
    }
    function receiveTokenDeposit(Token token, address user, uint amount) external {
        tokens[token][user] = tokens[token][user].add(amount);
        lastActiveTransaction[user] = block.number;
        require(token.transferFrom(user, this, amount));
        emit Deposit(address(token), user, amount, tokens[token][user]);
    }
    function requestHardWithdraw(bool _hardWithdraw) public {
        require((lastActiveTransaction[msg.sender]).sub(block.number) >= inactivityReleasePeriod);
        hardWithdrawRequested[msg.sender] = _hardWithdraw;
        lastActiveTransaction[msg.sender] = block.number;
        emit RequestHardWithdraw(msg.sender, _hardWithdraw);
    }
    function deposit() external payable {
        tokens[address(0)][msg.sender] = tokens[address(0)][msg.sender].add(msg.value);
        lastActiveTransaction[msg.sender] = block.number;
        emit Deposit(address(0), msg.sender, msg.value, tokens[address(0)][msg.sender]);
    }
    function setInactivityReleasePeriod(uint256 expiry) onlyAdmins public returns (bool success) {
        require(expiry <= 1 weeks);
        require(expiry >= 1 days);
        inactivityReleasePeriod = expiry;
        return true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function withdraw(address token, uint amount) public returns (bool) {
        require(block.number.sub(lastActiveTransaction[msg.sender]) >= inactivityReleasePeriod);
        require(tokens[token][msg.sender] >= amount);
        require(hardWithdrawRequested[msg.sender] != true);

        tokens[token][msg.sender] = tokens[token][msg.sender].sub(amount);

        if (token == address(0)) {
            msg.sender.transfer(amount);
        } else {
            require(Token(token).transfer(msg.sender, amount));
        }

        emit Withdrawal(token, msg.sender, amount, tokens[token][msg.sender]);

        return true;
    }
    function balanceOf(address token, address user) view public returns (uint256) {
        return tokens[token][user];
    }
}

