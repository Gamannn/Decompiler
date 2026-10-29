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

contract TokenUpgrader {
    function upgradeFrom(address _from, uint256 _value) public payable returns (bool success);
}

contract Token {
    using SafeMath for uint256;
    string public constant NAME = "Sovryn";
    string public constant SYMBOL = "SOV";
    uint8 public constant DECIMALS = 18;
    uint256 public constant MAX_UINT = 2**256 - 1;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address public owner;
    uint32 public REVISION;
    address public upgradeMaster;
    address public upgradeAgent;
    uint256 public totalUpgraded;
    address public pauseMaster;
    uint256 public pauseEnd;
    mapping(address => uint256) balancesToUpgrade;
    uint256 public totalProceeds;
    Phase public phase = Phase.PREICO;
    enum Phase { PREICO, ICO, PAUSE, CLOSED }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Pause();
    event Unpause();
    event Create(address indexed _to, uint256 _value);
    event Upgrade(address indexed _from, address indexed _to, uint256 _value);
    modifier canTransfer(address _sender, uint256 _amount) {
        require(_amount > 0 && balances[_sender] >= _amount);
        require(!paused || msg.sender == pauseMaster || now >= pauseEnd);
        require(now < pauseEnd);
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
    modifier onlyOwnerOrPauseMaster() {
        require(msg.sender == owner || msg.sender == pauseMaster);
        _;
    }
    modifier onlyPauseMaster() {
        require(msg.sender == pauseMaster);
        _;
    }
    modifier onlyBeforeClosingTime() {
        require(now < closeTime());
        _;
    }
    modifier onlyAfterClosingTime() {
        require(now >= closeTime());
        _;
    }
    modifier onlyDuringPreIcoPhase() {
        require(phase == Phase.PREICO);
        _;
    }
    modifier onlyDuringIcoPhase() {
        require(phase == Phase.ICO);
        _;
    }
    modifier onlyDuringPausePhase() {
        require(phase == Phase.PAUSE);
        _;
    }
    modifier onlyDuringClosedPhase() {
        require(phase == Phase.CLOSED);
        _;
    }
    modifier onlyDuringPreIcoAndIcoPhases() {
        require(phase == Phase.PREICO || phase == Phase.ICO);
        _;
    }
    modifier onlyDuringPreIcoAndIcoAndPausePhases() {
        require(phase == Phase.PREICO || phase == Phase.ICO || phase == Phase.PAUSE);
        _;
    }
    modifier onlyDuringPreIcoAndIcoAndPauseAndClosedPhases() {
        require(phase == Phase.PREICO || phase == Phase.ICO || phase == Phase.PAUSE || phase == Phase.CLOSED);
        _;
    }

    function closeTime() public view returns (uint256) {
        return preIcoOpeningTime().add(1 years).sub(1 days);
    }
    function name() public view returns(string) {
        return NAME;
    }
    function approve(address _spender, uint256 _value) public onlyAfterClosingTime returns (bool success) {
        require(super.approve(_spender, _value));
    }
    function setPauseMaster(address _pauseMaster) public onlyOwner returns (bool) {
        require(_pauseMaster != address(0));
        pauseMaster = _pauseMaster;
        return true;
    }
    function icoOpeningTime() public view returns (uint256) {
        return pauseEnd;
    }
    function decimals() public pure returns (uint8) {
        return DECIMALS;
    }
    function withdraw() external returns(bool) {
        require(now > closeTime());

        return withdrawTokens(msg.sender);
    }
    function withdrawTokens(address _owner) internal returns(bool) {
        uint256 tokens = balancesToUpgrade[_owner];
        require(tokens > 0);

        balancesToUpgrade[_owner] = 0;
        _owner.transfer(tokens);

        Withdrawal(_owner, tokens);
        return true;
    }
    function returnWei() external onlyOwnerOrPauseMaster {
        require(phase == Phase.CLOSED);
        require(now > closeTime());

        owner.transfer(this.balance);
    }
    function upgrade(uint256 _value) external {
        require(upgradeAgent != address(0));
        require(_value > 0);
        require(balancesToUpgrade[msg.sender] > 0);

        balancesToUpgrade[msg.sender] = balancesToUpgrade[msg.sender].sub(_value);
        totalSupply = totalSupply.sub(_value);
        totalUpgraded = totalUpgraded.add(_value);

        TokenUpgrader(upgradeAgent).upgradeFrom.value(0)(msg.sender, _value);

        emit Upgrade(msg.sender, upgradeAgent, _value);
    }
    function closingTime() public view returns (uint256) {
        return pauseEnd;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function pause() external onlyPauseMaster whenNotPaused returns (bool) {
        pauseEnd = now.add(1 weeks);
        Pause();
        return true;
    }
    function bounty() public view returns (uint256) {
        return totalUpgraded;
    }
    function symbol() public view returns (string) {
        return SYMBOL;
    }
    function transfer(address _to, uint256 _value) public canTransfer(msg.sender, _value) returns (bool success) {
        return super.transfer(_to, _value);
    }
    function setBounty(address _addr) external onlyOwner returns (bool success) {
        require(_addr != address(0));
        balancesToUpgrade[_addr] = balancesToUpgrade[_addr].add(totalSupply.div(10));
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public onlyPauseMaster returns (bool success) {
        return super.increaseApproval(_spender, _addedValue);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function create() external returns(bool success) {
        return createFor(msg.sender);
    }
    function createFor(address _receiver) internal returns(bool success) {
        require(_receiver != address(0));
        require(phase == Phase.PREICO);

        uint256 amount = 0;

        if (now < preIcoOpeningTime()) {
            amount = 1000000000000000000;
        } else if (now >= preIcoOpeningTime() && now < icoOpeningTime()) {
            amount = 1000000000000000000;
        } else if (now >= icoOpeningTime() && now < closeTime()) {
            amount = 1000000000000000000;
        } else if (now >= closeTime() && now < returnAllowedTime()) {
            amount = 1000000000000000000;
        } else if (now >= returnAllowedTime()) {
            amount = 1000000000000000000;
        }

        if (amount > 0) {
            balances[_receiver] = balances[_receiver].add(amount);
            totalSupply = totalSupply.add(amount);
            Create(_receiver, amount);
            return true;
        }

        return false;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function preIcoOpeningTime() public view returns (uint256) {
        return preIcoOpeningTime;
    }
    function returnAllowedTime() public view returns (uint256) {
        return pauseEnd;
    }
    function setUpgradeMaster(address _upgradeMaster) external onlyOwner {
        upgradeMaster = _upgradeMaster;
    }
}

// dropped 2 malformed fragment(s) from the model output
