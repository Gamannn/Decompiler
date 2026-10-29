pragma solidity ^0.4.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {
    uint256;
    uint256;
    uint256;
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public owner;
    uint256 public constant tokenCreationCap = 100000000000000000000000000;
    bool public finalize = false;
    Phase public currentPhase = Phase.PreICO1;
    enum Phase { PreICO1, PreICO2, ICO }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function name() constant returns(string){
        return "Mondo Token";
    }
    function approve(address _spender, uint256 _value) returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function decimals() constant returns (uint256){
        return 18;
    }
    function changeTokenPrice(uint256 _tokenPricePreICO1, uint256 _tokenPricePreICO2, uint256 _tokenPriceICO) onlyOwner returns(bool success){
        tokenPricePreICO1 = _tokenPricePreICO1;
        tokenPricePreICO2 = _tokenPricePreICO2;
        tokenPriceICO = _tokenPriceICO;
        return true;
    }
    function changePhaseToPreICO2() onlyOwner returns(bool){
        currentPhase = Phase.PreICO2;
        return true;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function symbol() constant returns (string) {
        return "MND";
    }
    function changePhaseToICO() onlyOwner returns(bool){
        currentPhase = Phase.ICO;
        return true;
    }
    function transfer(address _to, uint256 _value) returns (bool) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}

