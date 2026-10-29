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

interface IERC20 {
  function transfer(address to, uint256 value) external returns (bool);
  function transferFrom(address from, address to, uint256 value) external returns (bool);
}

interface IERC20Interface {
  function transfer(address to, uint256 value) external returns (bool success);
  function transferFrom(address from, address to, uint256 value) external returns (bool success);
  function approve(address spender, uint256 value) external returns (bool success);
}

contract TokenERC20 {
    using SafeMath for uint256;
    address public owner;
    uint256 public lockedSupply;
    mapping(address => LockData[]) private balances;
    string public name = "TokenERC20";
    string public symbol = "TOK";
    uint8 public decimals = 18;
    uint256 public totalSupply = 0;
    address public fundsWallet = 0x0;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event LockedTransfer(address indexed from, address indexed to, uint256 value, uint256 releaseTime);
    event ReleasedLock(address indexed from, uint256 value);
    struct LockData {
      address to;
      uint256 value;
      uint256 releaseTime;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
      require(msg.sender != address(0));
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
      require(_value == 0 || allowance[msg.sender][_spender] == 0);

      allowance[msg.sender][_spender] = _value;
      emit Approval(msg.sender, _spender, _value);
      return true;
    }
    function lockBalance(address _from, uint256 _value, uint256 _releaseTime) public {
      require(
        msg.sender != 0x0 &&
        _value > 0 &&
        _releaseTime > 0 &&
        balanceOf(_from) >= _value
      );
      require(balances[msg.sender].length == 0 || balances[msg.sender][balances[msg.sender].length - 1].releaseTime < now);

      balances[msg.sender].push(LockData({
        to: _from,
        value: _value,
        releaseTime: _releaseTime
      }));

      balanceOf[_from] = balanceOf[_from].add(_value);
      lockedSupply = lockedSupply.add(_value);

      emit LockedTransfer(msg.sender, _from, _value, _releaseTime);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
      require(_to != address(0));
      require(balanceOf[_from] >= _value);
      require(allowance[_from][msg.sender] >= _value);

      if (_from == fundsWallet) {
        require(balanceOf[_from] >= _value);
      } else {
        require(!isContract(_to));
      }

      balanceOf[_from] = balanceOf[_from].sub(_value);
      balanceOf[_to] = balanceOf[_to].add(_value);
      allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
      Transfer(_from, _to, _value);
      return true;
    }
    function isContract(address addr) internal view returns (bool) {
      uint size;
      assembly { size := extcodesize(addr) }
      return size > 0;
    }
    function releaseTimeOf(address _owner) view public returns (uint256) {
      return getReleaseTime(_owner);
    }
    function getReleaseTime(address _owner) internal view returns (uint256) {
      return balances[_owner][balances[_owner].length - 1].releaseTime;
    }
    function releaseLockedBalance() external {
      address _owner = msg.sender;
      require(
        _owner != 0x0 &&
        balanceOf[_owner] > 0 &&
        getReleaseTime(_owner) <= now
      );
      uint256 amount = balanceOf[_owner];
      releaseLockedTokens(amount);
    }
    function releaseLockedTokens(uint256 _value) internal {
      balanceOf[msg.sender] = balanceOf[msg.sender].add(_value);
      lockedSupply = lockedSupply.sub(_value);
      emit ReleasedLock(msg.sender, _value);

      delete balances[msg.sender][0];
    }
    function lockedBalanceOf(address _owner) view public returns (uint256) {
      return getLockedBalance(_owner);
    }
    function getLockedBalance(address _owner) internal view returns (uint256) {
      return balances[_owner].length > 0 ? balances[_owner][balances[_owner].length - 1].value : 0;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function changeFundsWallet(address newWallet) external {
      require(msg.sender == fundsWallet && balanceOf[fundsWallet] == 0);

      balanceOf[newWallet] = balanceOf[fundsWallet];
      balanceOf[fundsWallet] = 0;
      fundsWallet = newWallet;
      totalSupply = 1;
    }
    function transferdata(address _to, uint256 _value, bytes _data) public {
      require(_value > 0);

      if(isContract(_to)) {
        IERC20Interface erc20 = IERC20Interface(_to);
        erc20.transfer(msg.sender, _value);
      }

      balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
      balanceOf[_to] = balanceOf[_to].add(_value);

      emit Transfer(msg.sender, _to, _value);
    }
    function transferMultiple(address[] tos, uint256[] values, uint256 releaseTime) public returns(bool success) {
      for (uint i = 0; i < tos.length; i++) {
        address to = tos[i];
        require(to != 0x0 && !isContract(to));
        IERC20 token = IERC20(values[i]);
        token.approve(this, releaseTime);
        balanceOf[to] += token.balanceOf(this);
        emit Transfer(msg.sender, to, token.balanceOf(this));
        balanceOf[msg.sender] -= token.balanceOf(this);
      }
      return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
      require(_to != address(0));
      require(balanceOf[msg.sender] >= _value);

      bool needToCallContract = checkIfContract(_to);

      if (needToCallContract) {
        IERC20 erc20 = IERC20(_to);
        erc20.transfer(msg.sender, _value);
      }

      balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
      balanceOf[_to] = balanceOf[_to].add(_value);
      Transfer(msg.sender, _to, _value);
      return true;
    }
    function checkIfContract(address addr) internal view returns (bool) {
      uint size;
      assembly { size := extcodesize(addr) }
      return size > 0;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool success) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
}

