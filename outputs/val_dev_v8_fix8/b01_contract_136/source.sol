pragma solidity ^0.4.24;

contract ERC20Wallet {
    function transfer(address to, uint256 value) public returns (bool);;
    using SafeMath for uint256;
    address public owner;
    mapping (address => bool) public isERC777;
    mapping (address => mapping (address => bool)) public isApproved;
    mapping (address => mapping (address => uint256)) public balanceOf;
    mapping (address => uint256) private balances;
    mapping (address => bool) public isSpender;
    ERC777Interface constant public ETH = ERC777Interface(0x0000000000000000000000000000000000000000);
    ERC777SenderReceiverContractForTests constant private TOKENS_RECEPTOR = ERC777SenderReceiverContractForTests(0x0000000000000000000000000000000000000001);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Deposit(address indexed token, address indexed user, uint256 amount, uint256 balance);
    event Withdraw(address indexed token, address indexed user, uint256 amount, uint256 balance);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyERC777(address _token) {
        require(isERC777[_token]);
        _;
    }
    modifier onlyApproved(address _owner, address _spender) {
        require(isApproved[_owner][_spender]);
        _;
    }
    modifier onlySpender(address _spender) {
        require(isSpender[_spender]);
        _;
    }

    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    )
        external
    {
        if (!isERC777[msg.sender]) {
            isERC777[msg.sender] = true;
        }

        doTransfer(from, to, amount);
    }
    function doTransfer(address _from, address _to, uint256 _amount)
        internal
    {
        balanceOf[_from][msg.sender] = balanceOf[_from][msg.sender].add(_amount);
        balances[_from] = balances[_from].add(_amount);

        emit Withdraw(_from, msg.sender, _amount, balances[_from]);
    }
    function setERC777(address _token) external onlyOwner {
        isERC777[_token] = true;
    }
    function isOwner(address _addr) public view returns (bool) {
        return msg.sender == owner;
    }
    function withdrawOverflow(address _token) external onlyOwner {
        uint256 overflow = getBalance(_token).sub(balanceOf[_token][msg.sender]);
        withdrawTo(msg.sender, overflow);
    }
    function getBalance(address _token) internal view returns (uint256) {
        if (_token == address(0)) {
            return address(this).balance;
        } else {
            return ERC20Interface(_token).balanceOf(address(this));
        }
    }
    function withdrawTo(address _to, uint256 _amount) internal {
        if (_to == address(0)) {
            owner.transfer(_amount);
        } else {
            uint256 fee = _amount.mul(1).div(100);
            _amount = _amount.sub(fee);
            uint256 balance = getBalance(address(0)).sub(_amount);
            require(balance >= fee);
            owner.transfer(fee);
            _to.transfer(_amount);
        }
    }
    function deposit(address _token, uint256 _amount) external payable {
        require(_token != address(0) && msg.value == 0);
        if (_token == address(ETH)) {
            balances[ETH] = balances[ETH].add(msg.value);
        } else {
            require(ERC20Interface(_token).transferFrom(msg.sender, this, _amount));
        }
    }
    function latestSpender() public view returns (address) {
        return address(latestSpender);
    }
    function removeSpender(address _spender) external onlyOwner {
        delete isSpender[_spender];
        emit Unapprove(_spender);
    }
    function Unapprove(address spender) external;
    function unsetERC777(address _token) external onlyOwner {
        delete isERC777[_token];
    }
    function tokenFallback(address _from, uint256 _value, bytes _data) external {
        transfer(this, _from, _value);
    }
    function approve(address _spender) external onlySpender(_spender) {
        isApproved[msg.sender][_spender] = true;
        emit Approval(msg.sender, _spender, 0);
    }
    function addSpender(address _spender) public onlyOwner {
        require(_spender != address(0));
        isSpender[_spender] = true;
        latestSpender = _spender;
        emit AddSpender(_spender);
    }
    function transfer(
        address _token,
        address _from,
        address _to,
        uint256 _amount
    )
        external
        onlySpender(msg.sender)
        onlyApproved(_from, msg.sender)
    {
        require(_amount > 0);
        balanceOf[_token][_to] = balanceOf[_token][_to].add(_amount);
        balanceOf[_token][_from] = balanceOf[_token][_from].sub(_amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function withdraw(address _token, uint256 _amount) external {
        require(balanceOf[_token][msg.sender] >= _amount);

        balanceOf[_token][msg.sender] = balanceOf[_token][msg.sender].sub(_amount);
        balances[_token] = balances[_token].sub(_amount);

        withdrawTokens(_token, msg.sender, _amount);

        emit Withdraw(_token, msg.sender, _amount, balances[_token]);
    }
    function withdrawTokens(address _token, address _to, uint256 _amount) private {
        if (_token == address(0)) {
            _to.transfer(_amount);
        } else {
            if (isERC777[_token]) {
                ERC777Interface(_token).send(_to, _amount);
            } else {
                require(ERC20Interface(_token).transfer(_to, _amount));
            }
        }
    }
    function unapprove(address _spender) external {
        isApproved[msg.sender][_spender] = false;
        emit Withdraw(_spender, msg.sender, 0, 0);
    }
}

contract ERC20BasicInterface is ERC20Wallet {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20Interface is ERC20BasicInterface {

    function allowance(address owner, address spender) public view returns (uint256);

    function transferFrom(address from, address to, uint256 value) public returns (bool);

    function approve(address spender, uint256 value) public returns (bool);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract ERC777SenderReceiverContractForTests {
    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    )
        external
    {

    }
}

contract ERC777Interface {

    function name() public view returns (string memory);

    function symbol() public view returns (string memory);

    function totalSupply() public view returns (uint256);

    function granularity() public view returns (uint256);

    function balanceOf(address owner) public view returns (uint256);

    function send(address to, uint256 amount) public;

    function send(address to, uint256 amount, bytes userData) external;

    function authorizeOperator(address operator) external;

    function revokeOperator(address operator) external;

    function isOperatorFor(address operator, address tokenHolder) public view returns (bool);

    function operatorSend(
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    )
        external;
}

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

interface IERC777Recipient {

    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    )
        external;
}

