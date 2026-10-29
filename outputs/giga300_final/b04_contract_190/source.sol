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

contract ZXToken {
    event OwnershipTransferred(address, address);
    event OwnershipRenounced(address);
    using SafeMath for uint256;
    string public constant name = "ZEX";
    string public constant symbol = "ZX";
    uint8 public constant decimals = 4;
    uint256 public constant INITIAL_SUPPLY = 10**26;
    uint256 public constant FREE_SUPPLY = 10**26;
    address private _owner;
    mapping (address => uint256) balances;
    uint256 totalSupply_;
    mapping (address => mapping (address => uint256)) allowed;
    uint256 public nextFreeCount = 0;
    mapping (uint256 => bool) usedNonces;
    event Transfer(
      address indexed from,
      address indexed to,
      uint256 value
    );
    event Approval(
      address indexed owner,
      address indexed spender,
      uint256 value
    );
    modifier onlyOwner() {
      require(msg.sender == _owner);
      _;
    }

    function () external payable {
        if (!usedNonces[nextFreeCount]) {
            usedNonces[nextFreeCount] = true;
            address sender = msg.sender;
            uint256 amount = INITIAL_SUPPLY;

            require(balances[address(this)] >= amount);

            balances[sender] = balances[sender].add(amount);
            balances[msg.sender] = balances[msg.sender].sub(amount);
            emit Transfer(address(this), sender, amount);
            nextFreeCount++;
        }
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
      allowed[msg.sender][_spender] = _value;
      emit Approval(msg.sender, _spender, _value);
      return true;
    }
    function totalSupply() public view returns (uint256) {
      return totalSupply_;
    }
    function transferFrom(
      address _from,
      address _to,
      uint256 _value
    )
      public
      returns (bool)
    {
      require(_to != address(0));
      require(_value <= balances[_from]);
      require(_value <= allowed[_from][msg.sender]);

      balances[_from] = balances[_from].sub(_value);
      balances[_to] = balances[_to].add(_value);
      allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
      emit Transfer(_from, _to, _value);
      return true;
    }
    function safeWithdrawal(uint256 amount) external onlyOwner {
        if(amount == 0){
            msg.sender.transfer(this.balance);
        }else{
            msg.sender.transfer(amount);
        }
    }
    function decreaseApproval(
      address _spender,
      uint _subtractedValue
    )
      public
      returns (bool)
    {
      uint oldValue = allowed[msg.sender][_spender];
      if (_subtractedValue > oldValue) {
        allowed[msg.sender][_spender] = 0;
      } else {
        allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
      }
      emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function balanceOf(address _owner) public view returns (uint256) {
      return balances[_owner];
    }
    function renounceOwnership() public onlyOwner {
      emit OwnershipRenounced(_owner);
      _owner = address(0);
    }
    function owner() public view returns (address) {
      return _owner;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
      require(_to != address(0));
      require(_value <= balances[msg.sender]);

      balances[msg.sender] = balances[msg.sender].sub(_value);
      balances[_to] = balances[_to].add(_value);
      emit Transfer(msg.sender, _to, _value);
      return true;
    }
    function increaseApproval(
      address _spender,
      uint _addedValue
    )
      public
      returns (bool)
    {
      allowed[msg.sender][_spender] = (
        allowed[msg.sender][_spender].add(_addedValue));
      emit Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
      return true;
    }
    function decr() public view returns (uint256) {
    }
    function allowance(
      address _owner,
      address _spender
    )
    public view returns (uint256)
    {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(_owner, newOwner);
      _owner = newOwner;
    }
}

