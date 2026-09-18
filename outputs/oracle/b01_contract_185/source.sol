pragma solidity 0.4.15;

contract SharpeCrowdsale {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    SHP public shp;
    Trustee public trustee;
    address public etherEscrowAddress;
    address public bountyAddress;
    address public trusteeAddress;
    uint256 public founderTokenCount = 0;
    uint256 public reserveTokenCount = 0;
    uint256 public shpExchangeRate = 0;
    uint256 constant public CALLER_EXCHANGE_SHARE = 40;
    uint256 constant public RESERVE_EXCHANGE_SHARE = 30;
    uint256 constant public FOUNDER_EXCHANGE_SHARE = 20;
    uint256 constant public BOUNTY_EXCHANGE_SHARE = 10;
    uint256 constant public MAX_GAS_PRICE = 5000000000000;
    bool public paused;
    bool public closed;
    bool public allowTransfer;
    mapping(address => bool) public approvedAddresses;
    uint256 public etherPaid = 0;
    uint256 public totalContributions = 0;
    uint256 constant public FIRST_TIER_DISCOUNT = 5;
    uint256 constant public SECOND_TIER_DISCOUNT = 10;
    uint256 constant public THIRD_TIER_DISCOUNT = 20;
    uint256 constant public FOURTH_TIER_DISCOUNT = 30;
    uint256 public minPresaleContributionEther;
    uint256 public maxPresaleContributionEther;
    uint256 public minDiscountEther;
    uint256 public firstTierDiscountUpperLimitEther;
    uint256 public secondTierDiscountUpperLimitEther;
    uint256 public thirdTierDiscountUpperLimitEther;
    enum ContributionState {Paused, Resumed}
    enum AllowedContributionState {Whitelisted, NotWhitelisted, AboveWhitelisted, BelowWhitelisted, WhitelistClosed}
    event Contribution(uint256 etherAmount, address _caller);
    event NewSale(address indexed caller, uint256 etherAmount, uint256 tokensGenerated);
    event SaleClosed(uint256 when);
    event ContributionStateChanged(address caller, ContributionState contributionState);
    event AllowedContributionCheck(uint256 contribution, AllowedContributionState allowedContributionState);
    event ValidContributionCheck(uint256 contribution, bool isContributionValid);
    event DiscountApplied(uint256 etherAmount, uint256 tokens, uint256 discount);
    event ContributionRefund(uint256 etherAmount, address _caller);
    event CountersUpdated(uint256 preSaleEtherPaid, uint256 totalContributions);
    event WhitelistedUpdated(uint256 plannedContribution, bool contributed);
    event WhitelistedCounterUpdated(uint256 whitelistedPlannedContributions, uint256 usedContributions);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier notPaused() {
        require(!paused);
        _;
    }
    modifier notClosed() {
        require(!closed);
        _;
    }
    modifier isValidated() {
        require(msg.sender != 0x0);
        require(msg.value > 0);
        require(!isContract(msg.sender));
        require(tx.gasprice <= MAX_GAS_PRICE);
        _;
    }
    modifier isValidContribution() {
        require(validContribution());
        _;
    }

    function setAllowTransfer(bool _allowTransfer) public onlyOwner {
        allowTransfer = _allowTransfer;
    }
    function mintTokens(
        uint256 _tokens,
        address _destination
    )
        onlyOwner
    {
        shp.generateTokens(_destination, _tokens);
        NewSale(_destination, 0, _tokens);
    }
    function pauseContribution() public onlyOwner {
        paused = true;
    }
    function onTransfer(address, address, uint256) public returns (bool) {
        return allowTransfer;
    }
    function setShpExchangeRate(uint256 _shpExchangeRate) public onlyOwner {
        shpExchangeRate = _shpExchangeRate;
    }
    function transferOwnership(address _tokenController, address _trusteeOwner) public onlyOwner {
        require(closed);
        require(_tokenController != 0x0);
        require(_trusteeOwner != 0x0);
        shp.changeController(_tokenController);
        trustee.changeOwner(_trusteeOwner);
    }
    function pegEtherValues(
        uint256 _minDiscountEther,
        uint256 _firstTierDiscountUpperLimitEther,
        uint256 _secondTierDiscountUpperLimitEther,
        uint256 _thirdTierDiscountUpperLimitEther,
        uint256 _minPresaleContributionEther,
        uint256 _maxPresaleContributionEther
    )
        onlyOwner
    {
        minDiscountEther = _minDiscountEther;
        firstTierDiscountUpperLimitEther = _firstTierDiscountUpperLimitEther;
        secondTierDiscountUpperLimitEther = _secondTierDiscountUpperLimitEther;
        thirdTierDiscountUpperLimitEther = _thirdTierDiscountUpperLimitEther;
        minPresaleContributionEther = _minPresaleContributionEther;
        maxPresaleContributionEther = _maxPresaleContributionEther;
    }
    function onApprove(address, address, uint256) public returns (bool) {
        return allowTransfer;
    }
    function changeOwner(address _newOwner) onlyOwner {
        if(msg.sender == owner) {
            owner = _newOwner;
        }
    }
    function resumeContribution() public onlyOwner {
        paused = false;
    }
    function destroyTokens(
        uint256 _tokens,
        address _destination
    )
        onlyOwner
    {
        shp.destroyTokens(_destination, _tokens);
    }
    function closeSale() public onlyOwner {
        closed = true;
        SaleClosed(now);
    }
    function proxyPayment(address) public payable returns (bool) {
        return allowTransfer;
    }
    function setShp(address _shp) public onlyOwner {
        shp = SHP(_shp);
    }
}
