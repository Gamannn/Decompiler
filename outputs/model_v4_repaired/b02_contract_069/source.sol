pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract token is ERC20 {
    using SafeMath for uint256;
    string public constant name = "Token";
    string public constant symbol = "TOK";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 1000000000 * (10 ** uint256(decimals));
    uint256 public buyabletoken = 1000000000 * (10 ** uint256(decimals));
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address=>uint256)) allowed;
    uint256 public constant RATE = 1000;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event BuyTokens(address indexed buyer, uint256 value, uint256 amount);
    modifier onlyOwner(){
        require(msg.sender==owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns(bool){
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender,_spender,_value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value)public returns(bool){
        require(allowed[_from][msg.sender] >= _value && balances[_from]>=_value && _value > 0 );
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender]=allowed[_from][msg.sender].sub(_value);
        Transfer(_from,_to,_value);
        return true;
    }
    function balanceOf(address _owner)public view returns (uint256){
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value)public returns(bool){
        require(balances[msg.sender]>=_value&&_value>0);
        balances[msg.sender]=balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender,_to,_value);
        return true;
    }
    function allowance(address _owner,address _spender)public view returns(uint256){
        return allowed[_owner][_spender];
    }
    function setPrice(address _buyer, uint256 _value)public payable{
        uint256 tokens = _value.mul(RATE);
        require(tokens < buyabletoken);
        balances[_buyer] = balances[_buyer].add(tokens);
        balances[owner] = balances[owner].sub(tokens);
        buyabletoken = buyabletoken.sub(tokens);
        owner.transfer(_value);
    }
}

// dropped 1 malformed fragment(s) from the model output
