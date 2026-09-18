pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Token {
    using SafeMath for uint256;
    string public constant name = "Token";
    string public constant symbol = "TKN";
    uint8 public constant decimals = 18;
    uint256 public constant totalSupply = 100000000 * 10 ** uint256(decimals);
    uint256 public totalUpgraded;
    uint256 public totalProceeds;
    uint256 public phase;
    address public owner;
    address public upgradeMaster;
    address public upgradeAgent;
    uint256 public preIcoOpeningTime;
    uint256 public icoOpeningTime;
    uint256 public closingTime;
    uint256 public returnAllowedTime;
    address public pauseMaster;
    uint256 public pauseEnd;
    address public bounty;
    bool public pause;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Pause();
    event Unpause();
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
    modifier onlyPreIcoOpen() {
      require(now >= preIcoOpeningTime);
      _;
    }
    modifier onlyIcoOpen() {
      require(now >= icoOpeningTime && now < closingTime);
      _;
    }
    modifier onlyReturnAllowed() {
      require(now >= returnAllowedTime);
      _;
    }
    modifier onlyNotPaused() {
      require(!pause);
      _;
    }
    modifier onlyPaused() {
      require(pause);
      _;
    }

    function approve(address _spender, uint256 _value) public onlyNotPaused onlyOwner onlyPhaseFour returns (bool) {
      require(_value > 0);
      require(allowed[msg.sender][_spender] == 0);

      allowed[msg.sender][_spender] = _value;
      emit Approval(msg.sender, _spender, _value);
      return true;
    }
    function setPauseMaster(address newPauseMaster) onlyOwner public returns(bool success) {
      require(newPauseMaster != address(0));
      pauseMaster = newPauseMaster;
      return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyNotPaused onlyPreIcoOpen onlyOwnerOrPhaseFour returns (bool) {
      return super.transferFrom(_from, _to, _value);
    }
    function withdraw() external returns(bool) {
      require(now > returnAllowedTime);
      return _withdraw();
    }
    function returnWei() external onlyOwner onlyPhase5 onlyReturnAllowed {
      msg.sender.transfer(this.balance);
    }
    function upgrade(uint256 _value) public onlyUpgradeAgent onlyNotPaused {
      require(_value > 0);
      require(balances[msg.sender] > 0);

      balances[msg.sender] = balances[msg.sender].sub(_value);
      balances[upgradeAgent] = balances[upgradeAgent].add(_value);
      totalSupply = totalSupply.sub(_value);
      totalUpgraded = totalUpgraded.add(_value);
      upgradeAgent.upgradeTokens(msg.sender, _value);
      emit Transfer(msg.sender, upgradeAgent, _value);
    }
    function balanceOf(address _owner) public view returns (uint256) {
      return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public onlyPreIcoOpen onlyNotPaused returns (bool) {
      require(_to != address(0));
      if (msg.sender == owner && phase > 4) {
        return true;
      }
      return super.transfer(_to, _value);
    }
    function setUpgradeAgent(address agent, uint32 revision) onlyUpgradeMaster public {
      require(agent != address(0));
      require(upgradeAgent == address(0));
      require(agent != address(this));

      UpgradeAgent candidate = UpgradeAgent(agent);
      require(candidate.isUpgradeAgent());
      require(candidate.totalSupply() == totalSupply);

      upgradeAgent = agent;
      emit UpgradeAgentSet(upgradeAgent);
    }
    function setBounty(address _bounty) onlyOwner public returns(bool success) {
      require(_bounty != address(0));
      bounty = _bounty;
      return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public onlyPreIcoOpen onlyOwner returns (bool) {
      require(phase == 4);
      return super.increaseApproval(_spender, _addedValue);
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
      return allowed[_owner][_spender];
    }
    function REVISION() public view returns (address) {
      return upgradeMaster;
    }
    function create() public onlyPreIcoOpen returns(bool success) {
      uint256 amount = 1000000 * 10 ** uint256(decimals);
      balances[msg.sender] = balances[msg.sender].add(amount);
      totalSupply = totalSupply.add(amount);
      emit Transfer(0x0, msg.sender, amount);
      return true;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function setUpgradeMaster(address newUpgradeMaster) onlyOwner public {
      require(newUpgradeMaster != address(0));
      upgradeMaster = newUpgradeMaster;
    }
}

// dropped 1 malformed fragment(s) from the model output
