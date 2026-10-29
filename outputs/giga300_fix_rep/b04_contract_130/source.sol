pragma solidity ^0.4.18;

contract CryptoToken {
    address public owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public freezeOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Burn(address indexed from, uint256 value);
    event Freeze(address indexed from, uint256 value);
    event Unfreeze(address indexed from, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(_value > 0);
        require(balanceOf[msg.sender] >= _value);

        allowance[msg.sender][_spender] = _value;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value > 0);
        require(balanceOf[_from] >= _value);
        require(balanceOf[_to] + _value >= balanceOf[_to]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] = sub(balanceOf[_from], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);
        allowance[_from][msg.sender] = sub(allowance[_from][msg.sender], _value);

        Transfer(_from, _to, _value);
        return true;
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
    function withdrawEther(uint256 amountInWeis) onlyOwner public {
        owner.transfer(amountInWeis);
    }
    function burn(uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value);
        require(_value > 0);

        balanceOf[msg.sender] = sub(balanceOf[msg.sender], _value);
        totalSupply = sub(totalSupply,_value);
        Burn(msg.sender, _value);
        return true;
    }
    function unfreeze(uint256 _value) returns (bool success) {
          require(freezeOf[msg.sender] >= _value);
    require(_value > 0);

          freezeOf[msg.sender] = SafeMath.safeSub(freezeOf[msg.sender], _value);
    balanceOf[msg.sender] = SafeMath.safeAdd(balanceOf[msg.sender], _value);
          Unfreeze(msg.sender, _value);
          return true;
      }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(b <= a);
      return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
      uint256 c = a + b;
      assert(c>=a && c>=b);
      return c;
    }
    function assert(bool assertion) internal {
      if (!assertion) {
        throw;
      }
    }
    function transfer(address _to, uint256 _value) public {
        require(_to != address(0));
        require(_value > 0);
        require(balanceOf[msg.sender] >= _value);
        require(balanceOf[_to] + _value >= balanceOf[_to]);

        balanceOf[msg.sender] = sub(balanceOf[msg.sender], _value);
        balanceOf[_to] = add(balanceOf[_to], _value);

        Transfer(msg.sender, _to, _value);
    }
    function freeze(uint256 _value) returns (bool success) {
          require(balanceOf[msg.sender] >= _value);
    require(_value > 0);

          balanceOf[msg.sender] = SafeMath.safeSub(balanceOf[msg.sender], _value);
          freezeOf[msg.sender] = SafeMath.safeAdd(freezeOf[msg.sender], _value);
          Freeze(msg.sender, _value);
          return true;
      }
    function transferOwnership(address newOwner) onlyOwner {
        owner = newOwner;
    }
    function () public payable {}
}

