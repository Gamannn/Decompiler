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
    string public constant name = "Sovryn";
    string public constant symbol = "SOV";
    uint256 public constant decimals = 18;
    uint256 public constant tokenCreationCap = 1000000000 * 1 ether;
    bool public finalize = false;
    Phases public currentPhase = Phases.PreICO1;
    enum Phases { PreICO1, PreICO2, ICO }
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) returns(bool success) {
    	allowed[msg.sender][_spender] = _value;
    	Approval(msg.sender, _spender, _value);
    	return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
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
    function changeTokenPrice(uint256 _tokenPrice, uint256 _usdPrice, uint256 _minAmount) onlyOwner returns(bool){
        tokenPrice = _tokenPrice;
        usdPrice = _usdPrice;
        minAmount = _minAmount;
        return true;
    }
    function changePhaseToPreICO2() onlyOwner returns(bool){
        currentPhase = Phases.PreICO2;
        return true;
    }
    function balanceOf(address who) constant returns (uint256);
    function changePhaseToICO() onlyOwner returns(bool success){
        currentPhase = Phases.ICO;
        return true;
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
      return allowed[_owner][_spender];
    }
}

