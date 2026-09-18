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

contract ERC20Basic {
  uint256 public totalSupply;
  function balanceOf(address who) constant returns (uint256);
  function transfer(address to, uint256 value) returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) constant returns (uint256);
  function transferFrom(address from, address to, uint256 value) returns (bool);
  function approve(address spender, uint256 value) returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
  using SafeMath for uint256;

  mapping(address => uint256) balances;

  function transfer(address _to, uint256 _value) returns (bool) {
    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
  }

  function balanceOf(address _owner) constant returns (uint256 balance) {
    return balances[_owner];
  }

}

contract StandardToken is ERC20, BasicToken {

  mapping (address => mapping (address => uint256)) allowed;

  function transferFrom(address _from, address _to, uint256 _value) returns (bool) {
    var _allowance = allowed[_from][msg.sender];

    balances[_to] = balances[_to].add(_value);
    balances[_from] = balances[_from].sub(_value);
    allowed[_from][msg.sender] = _allowance.sub(_value);
    Transfer(_from, _to, _value);
    return true;
  }

  function approve(address _spender, uint256 _value) returns (bool) {

    require((_value == 0) || (allowed[msg.sender][_spender] == 0));

    allowed[msg.sender][_spender] = _value;
    Approval(msg.sender, _spender, _value);
    return true;
  }

  function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
    return allowed[_owner][_spender];
  }

}

contract MintableToken is StandardToken, Ownable {
  using SafeMath for uint256;
  event Mint(address indexed to, uint256 amount);
  event MintFinished();

  bool public mintingFinished = false;

  modifier canMint() {
    require(!mintingFinished);
    _;
  }

  function mint(address _to, uint256 _amount) onlyOwner canMint returns (bool) {
    totalSupply = totalSupply.add(_amount);
    balances[_to] = balances[_to].add(_amount);
    Mint(_to, _amount);
    Transfer(0x0, _to, _amount);
    return true;
  }

  function finishMinting() onlyOwner returns (bool) {
    mintingFinished = true;
    MintFinished();
    return true;
  }
}

contract ICO {
    using SafeMath for uint;
    uint public totalSupply = 1000000000 * 1 ether;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public owner;
    uint public constant decimals = 18;
    string public constant name = "Sovryn";
    string public constant symbol = "SOV";
    address public upgradeMaster;
    address public upgradeAgent;
    uint public totalUpgraded;
    address public pauseMaster;
    uint public pauseEnd;
    mapping (address => uint) balancesForUpgrade;
    uint public constant REVISION = 1;
    uint public bounty;
    Phase public phase = Phase.PREICO;
    enum Phase { PREICO, ICO, PAUSE, CLOSED }
    uint public icoOpeningTime;
    uint public returnAllowedTime;
    uint public closingTime;
    uint public totalProceeds;
    event Pause();
    event Unpause();
    event Create(address indexed creator, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Upgrade(address indexed from, address indexed to, uint256 value);
    event BountyTransfer(address indexed from, address indexed to, uint256 value);
    event Withdraw(address indexed receiver, uint256 value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyUpgradeMaster() {
      require(msg.sender == upgradeMaster);
      _;
    }
    modifier onlyUpgradeAgent() {
      require(msg.sender == upgradeAgent);
      _;
    }
    modifier onlyPauseMaster() {
      require(msg.sender == pauseMaster);
      _;
    }
    modifier atPhase(Phase _phase) {
      if (phase != _phase) throw;
      _;
    }
    modifier beforeOrAtPhase(Phase _phase) {
      if (phase > _phase) throw;
      _;
    }
    modifier afterOrAtPhase(Phase _phase) {
      if (phase < _phase) throw;
      _;
    }
    modifier whenPaused() {
      require(Pausable.isPaused());
      _;
    }
    modifier whenNotPaused() {
      require(!Pausable.isPaused());
      _;
    }

    function approve(address _spender, uint256 _value) whenPaused onlyOwner atPhase(Phase.CLOSED) returns (bool) {
      return super.approve(_spender, _value);
    }
    function setPauseMaster(address newPauseMaster) onlyOwner external returns (bool) {
      require(newPauseMaster != address(0));
      pauseMaster = newPauseMaster;
      return true;
    }
    function withdraw() external returns(bool) {
      require(now > pauseEnd);

      return super.withdraw();
    }
    function returnWei() external onlyOwner afterOrAtPhase(Phase.CLOSED) {
      require(now > returnAllowedTime);

      owner.transfer(this.balance);
    }
    function upgrade(uint _value) external {
      require(upgradeAgent != 0);
      require(_value > 0);
      require(balances[msg.sender] > 0);

      balances[msg.sender] = balances[msg.sender].sub(_value);
      totalSupply = totalSupply.sub(_value);
      totalUpgraded = totalUpgraded.add(_value);

      Upgrade(msg.sender, upgradeAgent, _value);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
      return balances[_owner];
    }
    function pause() onlyPauseMaster whenNotPaused returns (bool) {
      pauseEnd = now + 1 weeks;
      Pausable.pause();
      return true;
    }
    function setBounty(address _addr) onlyOwner external returns (bool) {
      require(_addr != address(0));
      bounty = _addr;
      return true;
    }
    function increaseApproval (address _spender, uint _addedValue)
      onlyPauseMaster
      returns (bool success) {
      return super.increaseApproval(_spender, _addedValue);
    }
    function transferOwnership(address newOwner) onlyOwner {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function preIcoOpeningTime() constant returns (uint) {
      return icoOpeningTime;
    }
    function setUpgradeMaster(address master) external onlyOwner {
      require(master != 0);
      upgradeMaster = master;
    }
}

// dropped 7 malformed fragment(s) from the model output
