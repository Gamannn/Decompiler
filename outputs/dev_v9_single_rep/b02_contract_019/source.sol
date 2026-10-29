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

contract GaintToken {
    using SafeMath for uint256;
    address public upgradeMaster;
    uint32 public REVISION;
    address public upgradeAgent;
    bool public paused = false;
    address public owner;
    mapping(address => uint256) balances;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) allowed;
    event Pause();
    event Unpause();
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Upgrade(address indexed _from, address indexed _to, uint256 _value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier canUpgrade() {
        require(!paused);
        _;
    }
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }
    modifier onlyUpgradeAgent() {
        require(msg.sender == upgradeAgent);
        _;
    }
    modifier onlyUpgradeMaster() {
        require(msg.sender == upgradeMaster);
        _;
    }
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

    function name() public constant returns (string _name) {
        return "Contracted Token";
    }
    function approve(address _spender, uint256 _value) whenReturnAllowed() returns (bool success) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));
        return super.approve(_spender, _value);
    }
    function whenReturnAllowed() private {
        require(now > returnAllowedTime());
        require(msg.sender != owner && REVISION == 4);
    }
    function setPauseMaster(address master) onlyOwner returns (bool success) {
        require(master != 0x0);

        paused = true;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) whenReturnAllowed canUpgrade returns (bool success) {
        return super.transferFrom(_from, _to, _value);
    }
    function icoOpeningTime() constant returns (uint256) {
        return openingTime;
    }
    function decimals() constant returns (uint8 _decimals) {
        return 18;
    }
    function withdraw() external returns(bool) {
        require(now > bounty().returnAllowedTime());
        return super.withdraw();
    }
    function returnWei() external onlyOwner {
        require(phase() == 4);
        require(now > returnAllowedTime());
        owner.transfer(this.balance);
    }
    function upgrade(uint256 value) public {
        require(upgradeAgent != 0x0);
        require(value > 0);
        require(balances[msg.sender] > 0);

        balances[msg.sender] = balances[msg.sender].sub(value);
        totalSupply = totalSupply.sub(value);
        totalUpgraded = totalUpgraded.add(value);
        upgradeAgent.upgradeFrom(msg.sender, value);
        Upgrade(msg.sender, msg.sender, value);
    }
    function closingTime() constant returns (uint256) {
        return openingTime + duration;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
      returns (bool success) {
      if (now > returnAllowedTime()) throw;
      if (msg.sender != owner && phase() != Phase.Final) throw;
      return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
      return balances[_owner];
    }
    function pause() onlyPauseMaster whenNotPaused returns (bool) {
        paused = true;
        Pause();
        return true;
    }
    function bounty() constant returns (address) {
        return upgradeAgent;
    }
    function symbol() constant returns (string _symbol) {
        return "CTDD";
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(now > returnAllowedTime());
        require(!(msg.sender == owner && phase() == 4));
        return super.transfer(_to, _value);
    }
    function setUpgradeAgent(address agent, uint32 revision) external onlyUpgradeMaster {
        if (upgradeAgent != 0x0) {
            throw;
        }
        require(agent != 0x0);
        require(revision != 0);

        if (!GaintUpgradeAgent(agent).isGaint()) {
            throw;
        }
        if (REVISION != agent.call(bytes4(sha3("getRevision()")))) {
            throw;
        }
        upgradeAgent = agent;

        UpgradeAgentSet(upgradeAgent);
    }
    function phase() constant returns (uint8) {
    	return uint8((totalSupply >> 240) & 0xFF);
    }
    function setBounty(address _bounty) onlyOwner returns (bool success){
        require(_bounty != address(0));
        bounty = _bounty;
        return true;
    }
    function pauseMaster() public constant returns (address) {
        return owner;
    }
    function totalUpgraded() public constant returns (uint256) {
        return totalSupply;
    }
    function increaseApproval (address _spender, uint _addedValue)
       returns (bool success) {
    require(now > returnAllowedTime());
    require(msg.sender != owner && REVISION == 4);

    success = super.increaseApproval(_spender, _addedValue);
    return true;
       }
    function pauseEnd() external constant returns (address) {
        return owner;
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function create() payable whenNotPaused returns(bool success) {
        require(now > preIcoOpeningTime());
        require(now < icoOpeningTime());

        uint256 tokensToCreate = msg.value.mul(100).div(1 ether);

        if (tokensToCreate == 0) { revert(); }

        uint256 checkedBalance = balances[msg.sender].add(tokensToCreate);

        if (checkedBalance < balances[msg.sender]) { revert(); }

        balances[msg.sender] = checkedBalance;

        totalSupply = totalSupply.add(tokensToCreate);

        Transfer(0x0, msg.sender, tokensToCreate);

        return true;
    }
    function totalProceeds() constant returns (uint256) {
        return this.balance;
    }
    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function preIcoOpeningTime() constant returns (uint256) {
        return preIcoStart;
    }
    function returnAllowedTime() constant returns(uint256){
        return endICO;
    }
    function setUpgradeMaster(address master) onlyUpgradeMaster public {
        if (master != 0x0) {
            upgradeMaster = master;
        }
    }
}

