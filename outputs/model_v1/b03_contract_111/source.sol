pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract RiceToken {
    using SafeMath for uint256;
    uint256 public constant SEEDS_TO_HATCH_1RICE = 86400;
    uint256 PSN = 10000;
    uint256 PSNH = 5000;
    bool public initialized = false;
    uint256 public marketSeeds;
    uint256 public STARTING_RICE;
    uint256 public ceoAddress;
    uint256 public lastHatch;
    uint256 public lastRice;
    uint256 public lastSeeds;
    uint256 public claimedSeeds;
    uint256 public hatcheryRice;
    mapping(address => uint256) public hatcheryRiceOf;
    mapping(address => uint256) public claimedSeedsOf;
    mapping(address => uint256) public marketSeedsOf;
    mapping(address => address) public referrals;
    event onRicePurchase(
        address indexed customerAddress,
        uint256 amount,
        uint256 price,
        uint256 timestamp,
        uint256 referralBonus
    );
    event onRiceRedemption(
        address indexed customerAddress,
        uint256 amount,
        uint256 price,
        uint256 timestamp
    );
    modifier onlyBagholders {
        require(hatcheryRiceOf[msg.sender] > 0);
        _;
    }
    modifier onlyStronghands {
        require(claimedSeedsOf[msg.sender] >= marketSeedsOf[msg.sender]);
        _;
    }
    modifier onlyCEO {
        require(msg.sender == ceoAddress);
        _;
    }
    modifier onlyNotInitialized {
        require(!initialized);
        _;
    }
    modifier onlyInitialized {
        require(initialized);
        _;
    }

    function buySeeds() payable public {
        require(initialized);
        uint256 seedsBought = purchaseSeeds(msg.value, msg.sender);
        marketSeedsOf[msg.sender] = marketSeedsOf[msg.sender].add(seedsBought);
    }
    function getSeedsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed = min(SEEDS_TO_HATCH_1RICE.sub(lastHatch.add(now.sub(lastHatch))), hatcheryRiceOf[adr]);
        return secondsPassed.mul(hatcheryRiceOf[adr]).div(PSN);
    }
    function getBalance() public view returns (uint256) {
        return this.balance;
    }
    function sellSeeds() public onlyInitialized onlyStronghands {

        uint256 seeds = claimedSeedsOf[msg.sender];
        uint256 rice = calculateSeedSell(seeds);

        claimedSeedsOf[msg.sender] = 0;
        lastHatch = now;
        marketSeedsOf[msg.sender] = 0;
        marketSeeds += rice;
        ceoAddress.transfer(rice.mul(PSNH).div(PSN));
        msg.sender.transfer(rice.sub(rice.mul(PSNH).div(PSN)));
    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) public view returns(uint256){
        return calculateTrade(rt,rs,bs,PSN,PSNH);
    }
    function calculateSeedSell(uint256 _rice) public view returns(uint256){
        return calculateTrade(_rice, hatcheryRiceOf[msg.sender], marketSeeds);
    }
    function seedMarket(uint256rice) public payable onlyNotInitialized {
        ceoAddress = msg.sender;
        marketSeeds = rice;
        initialized = true;
    }
    function devFee(uint256 amount) public view returns (uint256) {
        return amount.mul(PSN).div(PSNH);
    }
    function getMySeeds()
        view
        public
        returns(uint256)
    {
        return claimedSeedsOf[msg.sender].add(marketSeedsOf[msg.sender]).sub(getSeedsSinceLastHatch(msg.sender));
    }
    function calculateSeedBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketSeeds);
    }
    function getMyRice() public view returns(uint256){
        return hatcheryRiceOf[msg.sender];
    }
    function calculateSeedBuySimple(uint256 eth) public view returns(uint256){
        return calculateSeedBuy(eth, address(this).balance);
    }
}

// dropped 1 malformed fragment(s) from the model output
