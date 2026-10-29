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

contract TokenUpgradeAgent {
    using SafeMath for uint256;
    uint256 public originalSupply;
    address public newTokenContract;
    bool public isUpgradeAgent = true;
    function TokenUpgradeAgent(uint256 _originalSupply) {
        originalSupply = _originalSupply;
    }
    function shouldUpgrade(address _from) constant returns(bool);
    function upgradeFrom(address _from, uint256 _value) returns(bool);
}

contract Token {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public owner;
    uint32 public REVISION;
    address public upgradeMaster;
    TokenUpgradeAgent public upgradeAgent;
    uint256 public totalUpgraded;
    address public pauseMaster;
    uint256 public pauseEnd;
    mapping (address => uint256) balancesToReturn;
    address public bounty;
    Phase public phase = Phase.None;
    uint256 public preIcoOpeningTime;
    uint256 public icoOpeningTime;
    uint256 public returnAllowedTime;
    uint256 public closingTime;
    uint256 public totalProceeds;
    enum PauseState { NotPaused, Paused, Unpaused }
    enum Phase { None, PreICO, ICO, Return, Withdrawal }
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Upgrade(address indexed _from, address indexed _to, uint256 _value);
    event Pause();
    event Unpause();
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier canUpgrade() {
        require(getUpgradeState() == State.Upgradeable);
        _;
    }
    modifier cannotUpgrade() {
        require(getUpgradeState() != State.Upgradeable);
        _;
    }
    modifier atPhase(Phase _phase) {
        if(phase != _phase) throw;
        _;
    }
    modifier beforeClosingTime() {
        require(now < closingTime);
        _;
    }
    modifier afterClosingTime() {
        require(now > closingTime);
        _;
    }
    modifier whenNotPaused() {
        require(PauseState.Unpaused == getPauseState());
        _;
    }
    modifier whenPaused() {
        require(PauseState.Paused == getPauseState());
        _;
    }
    enum State { Approve, CannotUpgrade, Upgradeable, NotApprove }

    function getPauseState() private constant returns (PauseState) {
        if (now < pauseEnd) {
            return PauseState.Paused;
        } else {
            return PauseState.Unpaused;
        }
    }
    function getUpgradeState() private constant returns (State) {
        if (!isUpgradeAgent(upgradeAgent)) {
            return State.NotApprove;
        } else if (upgradeAgent.shouldUpgrade(this)) {
            return State.Upgradeable;
        } else {
            return State.CannotUpgrade;
        }
    }
    function name() constant returns(string) {
        return "Coined Token";
    }
    function approve(address _spender, uint256 _value) beforeClosingTime returns (bool success) {
        require((msg.sender != owner) || (phase == Phase.Withdrawal));
        super.approve(_spender, _value);
    }
    function setPauseMaster(address _newPauseMaster) onlyOwner returns (bool success) {
        require(_newPauseMaster != address(0));
        pauseMaster = _newPauseMaster;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) beforeClosingTime whenNotPaused returns (bool success) {
        require(_to != address(0));
        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function decimals() constant returns (uint8 _decimals) {
        return 18;
    }
    function withdraw() external afterClosingTime returns (bool) {
        return super.withdraw();
    }
    function returnWei() external {
        require(msg.sender == owner);
        require(phase == Phase.Withdrawal);
        require(now > returnAllowedTime);

        uint256 weiAmount = balancesToReturn[msg.sender];
        balancesToReturn[msg.sender] = 0;
        msg.sender.transfer(weiAmount);
        Transfer(msg.sender, 0, weiAmount);
    }
    function upgrade(uint256 _value) external {
        if (address(upgradeAgent) == 0) throw;
        if (_value <= 0) throw;
        if (balances[msg.sender] <= 0) throw;
        balances[msg.sender] = balances[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalUpgraded = totalUpgraded.add(_value);
        upgradeAgent.upgradeFrom(msg.sender, _value);
        Upgrade(msg.sender, msg.sender, _value);
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
       beforeClosingTime
       onlyOwner
       atPhase(Phase.Withdrawal)
       returns (bool success) {
       return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function pause() onlyOwner whenNotPaused returns (bool success) {
        pauseEnd = now + 1 weeks;
        Pause();
        return true;
    }
    function symbol() constant returns (string _symbol) {
        return "CTDD";
    }
    function transfer(address _to, uint256 _amount) external afterClosingTime returns (bool success) {
        require(!(msg.sender == owner && phase == Phase.Withdrawal));
        return super.transfer(_to, _amount);
    }
    function setUpgradeAgent(address agent, uint32 revision) external onlyOwner cannotUpgrade {
        if (isUpgradeAgent(agent)) revert();
        if (agent == 0x0) revert();
        if (revision == 0) revert();

        if (!isUpgradeAgent(agent)) revert();
        if (REVISION != revision) revert();

        upgradeAgent = TokenUpgradeAgent(agent);

        UpgradeAgentSet(upgradeAgent);
    }
    function setBounty(address _addr) onlyOwner returns (bool success){
        require(_addr != 0x0);
        bounty = _addr;
        return true;
    }
    function increaseApproval (address _spender, uint _addedValue)
        whenNotPaused
        returns (bool success) {
        require(_addedValue > 0);

        return super.increaseApproval(_spender, _addedValue);
    }
    function allowance(address _owner, address _spender) constant returns (uint remaining) {
        return allowed[_owner][_spender];
    }
    function create()
        external
        atPhase(Phase.PreICO)
        whenNotPaused
        returns (bool) {
        return doCreate();
    }
    function doCreate() private returns (bool) {
        require(msg.value >= 0.001 ether);

        uint256 tokens = msg.value.mul(1000).div(1 ether.sub(msg.value.div(1000 ether)));

        if (tokens > 0) {
            balances[msg.sender] = balances[msg.sender].add(tokens);
            totalSupply = totalSupply.add(tokens);
            Transfer(0, msg.sender, tokens);
        }

        if (msg.value > 0) {
            msg.sender.transfer(msg.value);
        }

        return true;
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setUpgradeMaster(address master) onlyOwner {
        require(master != address(0));
        upgradeMaster = master;
    }
}

