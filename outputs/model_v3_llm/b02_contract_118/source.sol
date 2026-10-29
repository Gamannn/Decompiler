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

contract EtherWallet {
    address private wallet;
    ERC20 private token;
    modifier onlyOwnerOrTokenContract() {
        require(msg.sender == wallet || msg.sender == address(token));
        _;
    }
    constructor(address _wallet, address _token) public payable {
        wallet = _wallet;
        token = ERC20(_token);
    }
    function () external payable {}
    function sendEther(address _to, uint256 _value) external payable onlyOwnerOrTokenContract {
        _to.transfer(_value);
    }
    function sendTokens(address _to, address _tokenAddress, uint256 _value) external payable onlyOwnerOrTokenContract {
        ERC20 _token = ERC20(_tokenAddress);
        _token.transfer(_to, _value);
    }
}

contract ERC20 {
    using SafeMath for uint256;
    mapping(address => bool) allowedIssuers;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) internal allowed;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 totalSupply_;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyAllowedIssuers() {
        require(allowedIssuers[msg.sender]);
        _;
    }

    constructor(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply_ = _totalSupply;
        balances[msg.sender] = totalSupply_;
        allowedIssuers[msg.sender] = true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function issueTokens(address _to, uint256 _amount) external onlyAllowedIssuers returns (bool) {
        require(_to != address(0));
        require(_amount > 0);

        balances[_to] = balances[_to].add(_amount);
        totalSupply_ = totalSupply_.add(_amount);
        emit Transfer(address(0), _to, _amount);
        return true;
    }
    function burnTokens(address _who, uint256 _value) external onlyAllowedIssuers returns (bool) {
        require(_who != address(0));
        require(_value <= balances[_who]);

        balances[_who] = balances[_who].sub(_value);
        totalSupply_ = totalSupply_.sub(_value);
        emit Transfer(_who, address(0), _value);
        return true;
    }
    function sendEther(address _to, uint256 _value) external payable onlyOwnerOrTokenContract {
        wallet.transfer(_value);
    }
    function sendTokens(address _to, address _tokenAddress, uint256 _value) external payable onlyOwnerOrTokenContract {
        ERC20 _token = ERC20(_tokenAddress);
        _token.transfer(_to, _value);
    }
}
