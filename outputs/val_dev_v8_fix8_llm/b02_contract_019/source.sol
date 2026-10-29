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
    bool public isTokenUpgradeAgent = true;
    function claimTokens(address _token, address _to) public;
    function upgradeFrom(address from, uint256 value) public;
}

contract Token {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public owner;
    uint32 public REVISION;
    TokenUpgradeAgent public upgradeMaster;
    TokenUpgradeAgent public upgradeAgent;
    uint256 public totalUpgraded;
    address public pauseMaster;
    uint256 public pauseEnd;
    mapping (address => uint256) balancesToReturn;
    address public bounty;
    Phases public phase = Phases.PREICO;
    uint256 public preIcoOpeningTime;
    uint256 public icoOpeningTime;
    uint256 public returnAllowedTime;
    uint256 public totalProceeds;
    enum Phases {PREICO, ICO, PAUSED, CLOSED}
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Pause();
    event Unpause();
    event Upgrade(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier canUpgrade() {
        require(getPhase() != Phases.CLOSED && getPhase() != Phases.PAUSED);
        _;
    }
    modifier onlyPayloadSize(uint numwords) {
       assert(msg.data.length == numwords * 32 + 4);
       _;
    }
    modifier onlyUpgradeAgent() {
        require(msg.sender == upgradeMaster);
        _;
    }
    modifier onlyBounty() {
        require(msg.sender == bounty);
        _;
    }
    modifier onlyPauseMaster() {
        require(msg.sender == pauseMaster);
        _;
    }

    function getPhase() internal constant returns(Phases) {
        if(now < preIcoOpeningTime) {
            return Phases.PREICO;
        } else if(now < icoOpeningTime) {
            return Phases.ICO;
        } else if(now < returnAllowedTime) {
            return Phases.PAUSED;
        } else {
            return Phases.CLOSED;
        }
    }
    function name() public constant returns (string _name) {
        return "Coined Token";
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(phase > Phases.PAUSED);
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));
        return super.approve(_spender, _value);
    }
    function setPauseMaster(address master) onlyOwner external returns(bool) {
        require(master != 0x0);
        pauseMaster = master;
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(now > pauseEnd);
        require(!(msg.sender == owner && getPhase() == Phases.CLOSED));
        return super.transferFrom(_from, _to, _value);
    }
    function decimals() constant returns (uint8 _decimals) {
        return 18;
    }
    function withdraw() external returns(bool) {
        require(now > pauseEnd);
        return super.withdraw();
    }
    function returnWei() external {
        require(msg.sender == owner);

        require(phase == Phases.CLOSED);
        require(now > returnAllowedTime);

        owner.transfer(this.balance);
    }
    function upgrade(uint256 value) external {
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
        return returnAllowedTime;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
        public
        returns (bool success) {
        require(now > pauseEnd);
        require((msg.sender != owner) || (getPhase() == Phases.CLOSED));
        return super.decreaseApproval(_spender, _subtractedValue);
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function pause() onlyPauseMaster whenNotPaused returns(bool success) {
        pauseEnd = now + 1 weeks;
        Pause();
        return true;
    }
    function whenNotPaused() constant returns(bool) {
        return pauseEnd == 0;
    }
    function symbol() constant returns(string) {
        return "CTD";
    }
    function transfer(address _to, uint256 _value) returns (bool success) {
        require(now > pauseEnd);
        require(!(msg.sender == owner && getPhase() == Phases.CLOSED));
        return super.transfer(_to, _value);
    }
    function setUpgradeAgent(address agent, uint32 revision) external onlyUpgradeMaster {
        require(upgradeAgent == 0x0);
        require(agent != 0x0 && revision != 0);

        assert(agent.isContract());

        if(!agent.call(bytes4(bytes32(sha3("isTokenUpgradeAgent()"))))) revert();

        if(TokenUpgradeAgent(agent).originalSupply() != totalSupply) revert();

        upgradeAgent = TokenUpgradeAgent(agent);
        UpgradeAgentSet(upgradeAgent);
    }
    function setBounty(address _bounty) onlyOwner returns(bool success){
        require(_bounty != address(0));
        bounty = _bounty;
        return true;
    }
    function increaseApproval (address _spender, uint _addedValue)
    onlyPauser
    returns (bool success) {
        return super.increaseApproval(_spender, _addedValue);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function create() payable returns(bool success) {
        require(phase == Phases.ICO);

        uint256 amount = msg.value.div(1000).mul(1000000000000000000);
        if(amount > 0) {
            balances[msg.sender] = balances[msg.sender].add(amount);
            totalSupply = totalSupply.add(amount);
            Transfer(this, msg.sender, amount);
        }

        if(!msg.sender.send(msg.value.sub(amount))) {
            throw;
        }

        return true;
    }
    function transferOwnership(address newOwner) onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setUpgradeMaster(address master) external onlyOwner {
        require(master != 0x0);
        upgradeMaster = master;
    }
}

