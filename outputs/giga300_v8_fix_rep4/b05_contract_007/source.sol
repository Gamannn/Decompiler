pragma solidity ^0.4.18;

contract VineyardInterface {
    function buildWinery(address _referral) public payable;
}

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

contract GrapeFarmer {
    bool public initialized;
    address public ceoAddress;
    address public ceoWallet;
    mapping (address => uint256) public vineyardVines;
    mapping (address => uint256) public purchasedGrapes;
    mapping (address => uint256) public lastHarvest;
    mapping (address => address) public referrals;
    uint256 public constant STARTING_VINES = 300;
    uint256 public constant VINE_CAPACITY_PER_LAND = 1000;
    uint256 public constant GRAPE_SECS_TO_GROW_VINE = 500000;
    uint256 public marketGrapes;
    mapping (address => uint256) public landMultiplier;
    mapping (address => uint256) public totalVineCapacity;
    mapping (address => uint256) public getMyWine;
    mapping (address => uint256) public wineProductionRate;
    uint256 public grapesToBuildWinery = 100000;
    uint256 public grapesToProduceBottle = 10;
    VineyardInterface public constant LAND_ADDRESS = VineyardInterface(0x2C1E693CCC537C8C98C73FAC0262CD7E18A3AD60);
    event Initialized();
    event TransferWalletOwnershipEvent(address newWallet);
    event BuildWineryEvent(address player, uint256 grapesUsed, uint256 grapesRemaining);
    event BuyGrapesEvent(address player, uint256 grapesBought, uint256 grapesPaidFor);
    event HarvestEvent(address player, uint256 grapesCollected);
    event ProduceWineEvent(address player, uint256 grapesUsed, uint256 wineProduced);
    event SellGrapesEvent(address player, uint256 grapesSold, uint256 grapesRemaining);
    modifier isInitialized() {
        require(initialized);
        _;
    }

    function getMyGrapes() public view returns (uint256) {
        return SafeMath.add(purchasedGrapes[msg.sender], getGrapesSinceLastHarvest(msg.sender));
    }
    function calculateGrapeBuy(uint256 ethValue, uint256 _etherPrice) public view returns (uint256) {
        return calculateTrade(ethValue, _etherPrice, marketGrapes);
    }
    function harvest(address _referral) isInitialized public {
        if(referrals[msg.sender] == 0 && referrals[msg.sender] != msg.sender){
            referrals[msg.sender] = msg.sender;
        }

        uint256 grapesSinceLastHarvest = getGrapesSinceLastHarvest(msg.sender);

        uint256 grapesToHarvest = SafeMath.div(grapesSinceLastHarvest, 1 seconds);

        vineyardVines[msg.sender] = SafeMath.add(vineyardVines[msg.sender], grapesToHarvest);

        if(vineyardVines[msg.sender] > lastHarvest[msg.sender]){
            vineyardVines[msg.sender] = lastHarvest[msg.sender];
        }

        purchasedGrapes[msg.sender] = 0;
        lastHarvest[msg.sender] = now;

        purchasedGrapes[referrals[msg.sender]] = SafeMath.add(purchasedGrapes[referrals[msg.sender]], SafeMath.div(SafeMath.mul(grapesSinceLastHarvest, 5), 100));
    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function setLandProductionMultiplier(address _farmer) public {
        uint256 multiplier = LAND_ADDRESS.landProductionMultiplier(_farmer);

        if(multiplier == 0){
            multiplier = 1;
        }

        uint256 finalMultiplier = SafeMath.mul(landMultiplier[_farmer],multiplier);

        if(finalMultiplier < landMultiplier[_farmer]){
            finalMultiplier = landMultiplier[_farmer];
        }

        landMultiplier[_farmer] = finalMultiplier;
        totalVineCapacity[_farmer] = SafeMath.div(SafeMath.mul(VINE_CAPACITY_PER_LAND,totalVineCapacity[_farmer]),finalMultiplier);
    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) public view returns (uint256) {
        return SafeMath.div(SafeMath.mul(SafeMath.add(rs,bs),SafeMath.div(rt,10000)),20000);
    }
    function calculateGrapeSell(uint256 numBottles) public view returns (uint256) {
        return calculateTrade(numBottles,marketGrapes,grapesToProduceBottle);
    }
    function seedMarket(uint256 grapePrice) public {
        require(marketGrapes == 0);

        initialized = true;
        marketGrapes = grapePrice;
    }
    function devFee(uint256 amount) public pure returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,3),100);
    }
    function buildWinery() isInitialized public {
        require(wineProductionRate[msg.sender] > landMultiplier[msg.sender]);
        uint256 myGrapes = getMyGrapes();
        require(myGrapes >= grapesToBuildWinery);

        myGrapes = SafeMath.sub(myGrapes, grapesToBuildWinery);
        purchasedGrapes[msg.sender] = myGrapes;
        lastHarvest[msg.sender] = now;
        wineProductionRate[msg.sender]++;
        grapesToBuildWinery = SafeMath.add(grapesToBuildWinery, 1000000);
        vineyardVines[msg.sender] = SafeMath.add(vineyardVines[msg.sender], 1000);
    }
    function getMyLandMultiplier() public view returns(uint256) {
        return landMultiplier[msg.sender];
    }
    function produceWine() isInitialized public {
        uint256 grapeCost = getGrapesToProduceBottle().mul(wineProductionRate[msg.sender]);
        uint256 grapesUsed = SafeMath.div(grapeCost,grapesToProduceBottle());
        purchasedGrapes[msg.sender] = 0;
        lastHarvest[msg.sender] = now;
        uint256 wineIncrease = SafeMath.div(grapeCost,grapesToProduceBottle());
        getMyWine[msg.sender] = SafeMath.add(getMyWine[msg.sender],wineIncrease);

    }
    function calculateGrapeBuySimple(uint256 ethValue) public view returns(uint256) {
        return calculateGrapeBuy(this.balance, ethValue);
    }
    function setLandProductionMultiplierCCUser(bytes32 _hash, address _player) public {
        require(msg.sender == ceoAddress);

        uint256 multiplier = LAND_ADDRESS.landProductionMultiplier(_hash);
        uint256 adjustedMultiplier = SafeMath.mul(multiplier, 3);
        if (adjustedMultiplier != SafeMath.div(SafeMath.mul(multiplier, 3), multiplier)) {
          adjustedMultiplier = SafeMath.mul(multiplier, 3);
        }

        uint256 finalMultiplier = SafeMath.add(adjustedMultiplier, 1);
        if (finalMultiplier < adjustedMultiplier) {
          finalMultiplier = adjustedMultiplier;
        }

        landMultiplier[_player] = finalMultiplier;
    }
    function buyGrapes() isInitialized public payable {

        require(msg.value <= SafeMath.sub(this.balance, msg.value));

        uint256 grapePrice = SafeMath.div(SafeMath.sub(this.balance, msg.value), SafeMath.mul(marketGrapes, 2));
        uint256 grapesBought = SafeMath.div(msg.value, grapePrice);

        marketGrapes = SafeMath.add(marketGrapes, grapesBought);

        ceoWallet.transfer(devFee(msg.value));

        purchasedGrapes[msg.sender] = SafeMath.add(purchasedGrapes[msg.sender], grapesBought);
    }
    function getWineProductionRate() public view returns(uint256) {
        return wineProductionRate[msg.sender];
    }
    function getGrapesToBuildWinery() public view returns(uint256) {
        return grapesToBuildWinery;
    }
    function transferWalletOwnership(address _newWallet) external {
        require(msg.sender == ceoAddress);
        require(_newWallet != address(0));

        ceoWallet = _newWallet;
    }
    function getGrapesSinceLastHarvest(address _player) public view returns (uint256) {
        uint256 secondsDiff = now.sub(lastHarvest[_player]);
        uint256 capacity = SafeMath.div(SafeMath.mul(totalVineCapacity[_player], 5), 100);
        uint256 grapesGrown = SafeMath.div(secondsDiff, GRAPE_SECS_TO_GROW_VINE);

        return SafeMath.add(SafeMath.mul(grapesGrown, landMultiplier[_player]), capacity);
    }
    function getMyVines() public view returns(uint256) {
        return vineyardVines[msg.sender];
    }
    function addFreeVineyard(address _player) isInitialized public {
        require(msg.sender == ceoAddress);

        require(vineyardVines[_player] == 0);

        setupPlayer(_player);
    }
    function setupPlayer(address _player) internal {
        lastHarvest[_player] = now;
        vineyardVines[_player] = STARTING_VINES;
        wineProductionRate[_player] = 1;
        getMyWine[_player] = 1;
        totalVineCapacity[_player] = VINE_CAPACITY_PER_LAND;
    }
    function sellGrapes() isInitialized public {
        uint256 grapesToSpend = getMyGrapes();

        if(grapesToSpend > marketGrapes){
            grapesToSpend = marketGrapes;
        }

        uint256 grapePrice = calculateGrapeSell(grapesToSpend);

        uint256 grapeValue = SafeMath.div(SafeMath.mul(grapePrice,grapesToSpend),1000000000000000000);

        purchasedGrapes[msg.sender] = SafeMath.sub(purchasedGrapes[msg.sender],grapesToSpend);
        lastHarvest[msg.sender] = now;

        marketGrapes = SafeMath.add(marketGrapes,grapesToSpend);

        ceoWallet.transfer(grapeValue);

        msg.sender.transfer(SafeMath.sub(grapeValue,devFee(grapeValue)));
    }
    function getFreeVines() isInitialized public {
        require(vineyardVines[msg.sender] == 0);

        initializePlayer(msg.sender);
    }
    function initializePlayer(address _player) internal {
        lastHarvest[_player] = now;
        vineyardVines[_player] = STARTING_VINES;
        landMultiplier[_player] = 1;
        wineProductionRate[_player] = 1;
        totalVineCapacity[_player] = VINE_CAPACITY_PER_LAND;
    }
    function wineInCellar(address _player) public view returns(uint256) {
        return getMyWine[_player];
    }
}

