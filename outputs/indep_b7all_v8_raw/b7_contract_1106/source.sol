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

contract Ownable {
  address public owner;

  event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);

  constructor() public {
    owner = msg.sender;
  }

  modifier onlyOwner() {
    require(msg.sender == owner);
    _;
  }

  function transferOwnership(address newOwner) public onlyOwner {
    require(newOwner != address(0));
    emit OwnershipTransferred(owner, newOwner);
    owner = newOwner;
  }

}

contract Pausable is Ownable {
  event Pause();
  event Unpause();

  bool public paused = false;

  modifier whenNotPaused() {
    require(!paused);
    _;
  }

  modifier whenPaused() {
    require(paused);
    _;
  }

  function pause() onlyOwner whenNotPaused public {
    paused = true;
    emit Pause();
  }

  function unpause() onlyOwner whenPaused public {
    paused = false;
    emit Unpause();
  }
}

contract GBTToken is Ownable, Pausable {
    using SafeMath for uint256;
    address public GBTAddress;
    uint256 public totalSupply;
    bool public paused = false;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    string public name = "GBT Token";
    string public symbol = "GBT";
    uint8 public decimals = 18;
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function approve(address _spender, uint256 _value) public whenNotPaused returns (bool success) {
        return super.approve(_spender, _value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        checkFreezed(_from);
        checkFreezed(_to);
        return super.transferFrom(_from, _to, _value);
    }
    function checkFreezed(address addr) internal{
    	require(GBTAddress!=0x0);
    	GBTContractInterface gbtc=GBTContractInterface(GBTAddress);
    	gbtc.freezeTransfer(addr,false);
    }
    function unpause() onlyOwner whenPaused public returns (bool) {
      paused = false;
      emit Unpause();
      return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
      return balances[_owner];
    }
    function pause() onlyOwner whenNotPaused public returns (bool) {
      paused = true;
      emit Pause();
      return true;
    }
    function setGBT(address _addr) public onlyOwner{
        GBTAddress = _addr;
    }
    function transfer(address _to, uint256 _value) public whenNotPaused returns (bool) {
      checkAllowance(_msgSender());
      checkAllowance(_to);
      super.transfer(_to, _value);
    }
    function _msgSender() internal view returns (address payable sender) {
        return msg.sender;
    }
    function checkAllowance(address _addr) internal{
    	require(GBTAddress!=address(0));
    	GBTTokenInterface GBTContract=GBTTokenInterface(GBTAddress);
    	GBTContract.checkUser(_addr);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner) public onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}

