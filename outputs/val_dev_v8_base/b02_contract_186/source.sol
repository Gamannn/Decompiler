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

contract PotatoCoin {
    using SafeMath for uint256;
    address public owner;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    uint256 public mulFactor = 1000000000000000000;
    mapping (address => mapping (address => uint256)) allowed;
    string public name = "Potato Coin";
    string public symbol = "POTATO";
    uint public decimals = 18;
    uint256 public INITIAL_SUPPLY = 1000000000000000000000000000;
    uint256 public INITIAL_mulFactor = 1000000000000000000;
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function approve(address _spender, uint256 _value) returns (bool) {
      allowed[msg.sender][_spender] = _value;
      Approval(msg.sender, _spender, _value);
      return true;
    }
    function addNewPotatoCoinsForSale(uint256 amountToSell) external onlyOwner{
    	balances[owner] -= amountToSell;
    	balances[this] += amountToSell;
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool) {
      var _allowance = allowed[_from][msg.sender];

      balances[_from] = balances[_from].sub(_value);
      balances[_to] = balances[_to].add(_value);
      allowed[_from][msg.sender] = _allowance.sub(_value);
      Transfer(_from, _to, _value);
      return true;
    }
    function balanceOf(address who) constant returns (uint256);
    function destroy() onlyOwner {
      selfdestruct(owner);
    }
    function transferFunds(address _to, uint256 _value) onlyOwner {
      transfer(_to, _value);
    }
    function buy() payable {
    	var amount = msg.value.mul(mulFactor).div(1000000000000000000);
    	balances[msg.sender] = amount;
    	Transfer(this, msg.sender, amount);
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
      balances[msg.sender] = balances[msg.sender].sub(_value);
      balances[_to] = balances[_to].add(_value);
      Transfer(msg.sender, _to, _value);
      return true;
    }
    function setMulFactor(uint256 newMulFactor) external onlyOwner{
    	mulFactor = newMulFactor;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) onlyOwner {
      owner = newOwner;
    }
}

