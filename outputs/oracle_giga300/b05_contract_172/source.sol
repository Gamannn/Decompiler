pragma solidity ^0.4.13;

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

contract AUSCOIN {
    using SafeMath for uint256;
    uint256 public totalSupply;
    address public owner;
    string public constant name="AUSCOIN";
    string public symbol="AUS";
    string public constant version = "1.0";
    uint256 public constant decimals = 18;
    uint256 public constant MAX_SUPPLY=63000000*10**decimals;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event GetETH(address indexed _from, uint256 _value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool)
    	{
    allowed[msg.sender][_spender] = _value;
    Approval(msg.sender, _spender, _value);
    return true;
    	}
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool)
    	{
    require(_to != address(0));
    uint256 _allowance = allowed[_from][msg.sender];

    balances[_from] = balances[_from].sub(_value);
    balances[_to] = balances[_to].add(_value);
    allowed[_from][msg.sender] = _allowance.sub(_value);
    Transfer(_from, _to, _value);
    return true;
    	}
    function balanceOf(address _owner) public constant returns (uint256 balance)
    	{
    return balances[_owner];
    	}
    function etherProceeds() external
    	onlyOwner
    {
    	if(!msg.sender.send(this.balance)) revert();
    }
    function transfer(address _to, uint256 _value) public  returns (bool)
    {
    require(_to != address(0));

    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
    	}
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining)
    	{
    return allowed[_owner][_spender];
    	}
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function () payable external
    {
    	GetETH(msg.sender,msg.value);
    }
}

