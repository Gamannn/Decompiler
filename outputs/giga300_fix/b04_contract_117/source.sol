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

contract EthexExchange {
    using SafeMath for uint256;
    EthexToken token;
    address public wallet;
    bool public ownerChanged;
    bool public ethResources;
    uint256 public endTime;
    uint256 public ethCommission;
    event OwnerChanged(address indexed oldOwner, address indexed newOwner);
    modifier onlyOwner {
        require(msg.sender == wallet);
        _;
    }
    modifier timeLimit {
        require(now < endTime);
        _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    constructor(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        balances[msg.sender] = _totalSupply;
        emit Transfer(address(0), msg.sender, _totalSupply);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_value > 0 && balances[msg.sender] >= _value);
        balances[msg.sender].sub(_value);
        balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_value > 0 && balances[_from] >= _value && allowed[_from][msg.sender] >= _value);
        balances[_from].sub(_value);
        balances[_to].add(_value);
        allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function setWallet() external onlyOwner {
        ownerChanged = true;
        wallet = msg.sender;
    }
    function transferTokens(address _from, address _to, uint256 _value) external onlyOwner {
        require(!ethResources);
        token.transfer(_to, _value);
    }
    function transferEth(address _to, uint256 _amount) external onlyOwner {
        require(_to != address(0));
        require(address(this).balance >= _amount);
        require(_to != address(token));
        require(ethResources());
        _to.transfer(_amount);
        emit Transfer(address(this), _to, _amount);
    }
    function () external payable {
        require(isAccepting());
        emit Deposit(msg.sender, msg.value);
        if (address(this).balance == 0.1 ether) {
            ownerChanged = true;
        }
        uint256 tokens = address(this).balance.div(100);
        wallet.transfer(tokens);
        ethCommission = ethCommission.add(tokens);
    }
    function isAccepting() internal view returns(bool) {
        return msg.value != 0 || address(this).balance > 0.1 ether;
    }
}

contract EthexToken is ERC20 {
    constructor() public ERC20("Ethereum Exchange Token", "EXX", 18, 1000000000000000000000000000) {}
}

