pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract TokenSale {
    using SafeMath for uint256;
    string public constant name = "Token Sale";
    string public constant symbol = "TS";
    uint8 public constant decimals = 18;
    uint256 public constant totalSupply = 10000000 * 10 ** uint256(decimals);
    uint256 public constant buyabletoken = 1000000 * 10 ** uint256(decimals);
    uint256 public constant RATE = 1000000000000000000;
    address public owner;
    uint256 public price;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier validAddress(address _to) {
      require(_to != address(0));
      _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
      allowed[msg.sender][_spender] = _value;
      emit Approval(msg.sender, _spender, _value);
      return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
      require(allowed[_from][msg.sender] >= _value && balances[_from] >= _value && _value > 0);

      balances[_to] = balances[_to].sub(_value);
      balances[_from] = balances[_from].sub(_value);
      allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
      Transfer(_from, _to, _value);
      return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
      return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
      require(balances[msg.sender] >= _value && _value > 0);
      balances[msg.sender] = balances[msg.sender].sub(_value);
      balances[_to] = balances[_to].add(_value);
      emit Transfer(msg.sender, _to, _value);
      return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function setPrice(address _receiver, uint256 _price) external payable onlyOwner {
      require(_price.mul(buyabletoken).div(totalSupply) < price);

      balances[_receiver] = balances[_receiver].add(_price.mul(buyabletoken).div(price));

      balances[owner] = balances[owner].sub(_price.mul(buyabletoken).div(price));

      totalSupply = totalSupply.sub(_price.mul(buyabletoken).div(price));

      if (_receiver != address(0)) {
        _receiver.transfer(_price);
      }
    }
}

// dropped 1 malformed fragment(s) from the model output
