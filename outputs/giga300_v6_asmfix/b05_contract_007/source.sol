pragma solidity ^0.4.18;

contract GrapevineFarmerCoreInterface {

    function getMyGrapes(address _player) public view returns (uint256);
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

contract GrapevineFarmer {
    bool public initialized;
    address public ceoAddress;
    address public ceoWallet;
    address constant public LAND_ADDRESS = 0x2C1E693CCC537c8c98C73FAC0262CD7e18A3AD60;
    uint256 constant public STARTING_VINES = 180;
    uint256 constant public VINE_CAPACITY_PER_LAND = 1000;
    uint256 constant public GRAPE_SECS_TO_GROW_VINE = 10 minutes;
    uint256 constant public GRAPES_TO_PRODUCE_BOTTLE = 10000;
    uint256 constant public GRAPES_TO_BUILD_WINERY = 1000000000;
    uint256 constant private GRAPES_TO_BUILD_WINEYARD = 100000000000;
    uint256 constant private WINERY_COST = 1 ether;
    uint256 constant private MARKET_GRAPES = 1000000000000000000;
    uint256 constant private DEV_FEE = 1000;
    uint256 constant private WINEYARD_COST = 100000000000000000000;
    uint256 constant private WINEYARD_REDUCTION = 10000000000000000000;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL = 1 days;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_MAX = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_MIN = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_INITIAL = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT = 1;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT = 10;
    uint256 constant private WINEYARD_REDUCTION_INTERVAL_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_DECREMENT_THRESHOLD_COUNT_INCREMENT = 1;

    function getMyGrapes() public view returns(uint256) {
        return SafeMath.add(getGrapesSinceLastHarvest(msg.sender), getMyVines());
    }
    function purchasedGrapes(address _player) public view returns(uint256) {
        return balances[_player];
    }
    function calculateGrapeBuy(uint256 eth, uint256 contractBalance) public view returns (uint256) {
        return calculateTrade(eth, contractBalance, MARKET_GRAPES);
    }
    function harvest(address _referral) public {
        require(initialized);

        address referral = referrals[msg.sender];
        if(referral != msg.sender && referral == address(0)) {
            referral = msg.sender;
        }

        uint256 grapes = getMyGrapes(msg.sender);
        uint256 vines = getMyVines();
        uint256 grapePrice = calculateGrapeBuy(grapes, vines);
        uint256 newGrapes = SafeMath.add(grapes, grapePrice);
        uint256 myGrapes = getMyGrapes(msg.sender);
        if(newGrapes > myGrapes) {
            newGrapes = myGrapes;
        }

        purchasedGrapes(msg.sender) = 0;
        lastHarvest(msg.sender) = now;

        uint256 grapesForReferral = SafeMath.div(grapePrice, 5);
        uint256 grapesForOwner = SafeMath.sub(grapePrice, grapesForReferral);
        purchasedGrapes(referral) = SafeMath.add(purchasedGrapes(referral), grapesForReferral);
    }
    function getBalance() public view returns (uint256) {
        return this.balance;
    }
    function setLandProductionMultiplier(address _farmer) public {
        uint256 _multiplier = SafeMath.mul(landMultiplier(_farmer), 2);

        _setLandProductionMultiplier(_farmer, _multiplier);
    }
    function _setLandProductionMultiplier(address _farmer, uint256 _multiplier) internal {
        uint256 _newMultiplier = _multiplier;

        if (_newMultiplier < 1) {
            _newMultiplier = 1;
        } else if (_newMultiplier > 9) {
            _newMultiplier = 9;
        }

        _updateLandProductionMultiplier(_farmer, _newMultiplier);
    }
    function _updateLandProductionMultiplier(address _farmer, uint256 _multiplier) internal {
        playerLand[_farmer].productionMultiplier = _multiplier;
        playerLand[_farmer].productionRate = calculateLandProductionRate(_farmer);
    }
    function totalVineCapacity(address _player) public view returns(uint256) {
        return VINE_CAPACITY_PER_LAND * SafeMath.div(SafeMath.sub(now, lastHarvest(_player)), GRAPE_SECS_TO_GROW_VINE);
    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) public pure returns (uint256){

        return SafeMath.div(SafeMath.mul(1000,SafeMath.add(rt,SafeMath.div(SafeMath.mul(bs,rt),rs))),1000);

    }
    function calculateGrapeSell(uint256 _grapes) public view returns(uint256){
        return calculateTrade(_grapes,MARKET_GRAPES,SafeMath.div(SafeMath.mul(this.balance,GRAPES_TO_PRODUCE_BOTTLE),SafeMath.add(GRAPES_TO_PRODUCE_BOTTLE,MARKET_GRAPES)));
    }
    function seedMarket(uint256 _grapes) public payable {
        require(initialized == false);

        initialized = true;
        MARKET_GRAPES = _grapes;
    }
    function devFee(uint256 _grapes) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(_grapes,DEV_FEE),10000);
    }
    function buildWinery() external {
        require(initialized);

        uint256 grapePrice = calculateGrapeBuy(0, msg.sender);
        uint256 grapesNeeded = GRAPES_TO_BUILD_WINERY;

        require(grapesNeeded > SafeMath.sub(getMyGrapes(msg.sender), grapePrice));

        uint256 wineryCost = WINERY_COST;

        require(wineryCost < balanceOf());

        balances[msg.sender] = SafeMath.sub(balances[msg.sender], wineryCost);

        wineryCount[msg.sender]++;

        wineryCost = SafeMath.add(wineryCost, WINEYARD_REDUCTION_INTERVAL_COUNT_INITIAL);

        balances[LAND_ADDRESS] = SafeMath.sub(balances[LAND_ADDRESS], WINEYARD_COST);

        balances[msg.sender] = SafeMath.sub(balances[msg.sender], WINEYARD_COST);

        balances[LAND_ADDRESS] = SafeMath.sub(balances[LAND_ADDRESS], WINEYARD_REDUCTION_INTERVAL_COUNT_INITIAL);

        balances[msg.sender] = SafeMath.sub(balances[msg.sender], WINEYARD_REDUCTION_INTERVAL_COUNT_INITIAL);
    }
    function getMyLandMultiplier() public view returns(uint256) {
        return landMultipliers[msg.sender];
    }
    function lastHarvest(address _player) public view returns (uint256) {
        return lastHarvests[_player];
    }
    function vineyardVines(address _player) public view returns(uint256) {
        return vineyards[_player];
    }
    function produceWine() public {
        require(initialized);

        uint256 grapesUsed = getGrapesToProduceWine();

        uint256 grapesToUse = SafeMath.div(SafeMath.mul(purchasedGrapes(msg.sender), grapesUsed), GRAPES_TO_PRODUCE_BOTTLE);

        uint256 wineProduced = SafeMath.div(grapesToUse, GRAPES_TO_PRODUCE_BOTTLE);

        purchasedGrapes(msg.sender) = 0;

        lastHarvest(msg.sender) = now;

        wineInCellar(msg.sender) = SafeMath.add(wineInCellar(msg.sender), wineProduced);

        wineProductionRate(msg.sender) = SafeMath.add(wineProductionRate(msg.sender), wineProduced);
    }
    function getGrapesToProduceWine() internal view returns(uint256) {
        return SafeMath.div(getMyGrapes(msg.sender), GRAPES_TO_PRODUCE_BOTTLE);
    }
    function grapesToProduceBottle() public view returns(uint256) {
        return GRAPES_TO_PRODUCE_BOTTLE;
    }
    function calculateGrapeBuySimple(uint256 eth) public view returns(uint256) {
        return calculateGrapeBuy(eth, this.balance);
    }
    function setLandProductionMultiplierCCUser(bytes32 _key, address _referral) public {
        require(msg.sender == ceoAddress);

        uint256 multiplier = GrapevineFarmerCoreInterface(LAND_ADDRESS).landMultiplier(_referral);
        uint256 reduction = SafeMath.div(SafeMath.mul(multiplier, WINEYARD_REDUCTION), multiplier);
        uint256 newReduction = reduction;

        for (uint256 i = 0; i < WINEYARD_REDUCTION_INTERVAL_COUNT; i++) {
            if (newReduction != reduction) {
                break;
            } else {
                newReduction = SafeMath.add(reduction, WINEYARD_REDUCTION);
            }
        }

        if (newReduction != reduction) {
            reduction = newReduction;
        }

        uint256 totalReduction = SafeMath.add(reduction, WINEYARD_REDUCTION);

        if (totalReduction < reduction) {
            totalReduction = reduction;
        }

        WINEYARD_REDUCTION = totalReduction;

        WINEYARD_REDUCTION_INTERVAL_COUNT = WINEYARD_REDUCTION_INTERVAL_COUNT_INITIAL;

        WINEYARD_REDUCTION_INTERVAL_COUNT_MAX = WINEYARD_REDUCTION_INTERVAL_COUNT_MAX;
        WINEYARD_REDUCTION_INTERVAL_COUNT_MIN = WINEYARD_REDUCTION_INTERVAL_COUNT_MIN;
    }
    function grapesToBuildWinery() public view returns(uint256) {
      return GRAPES_TO_BUILD_WINERY;
    }
    function buyGrapes() external payable {
        require(initialized);

        uint256 grapePrice = SafeMath.sub(this.balance, msg.value);

        require(msg.value <= grapePrice);

        uint256 grapesBought = SafeMath.div(SafeMath.mul(grapePrice, msg.value), this.balance);

        uint256 grapesToMint = calculateGrapeBuy(grapesBought, msg.value);

        uint256 grapesToDev = devFee(grapesToMint);

        uint256 grapesToPlayer = SafeMath.sub(grapesToMint, grapesToDev);

        GRAPES_MINTED = SafeMath.add(GRAPES_MINTED, grapesToMint);

        ceoWallet.transfer(devFee(msg.value));

        balances[msg.sender] = SafeMath.add(balances[msg.sender], grapesToPlayer);
    }
    function getWineProductionRate() public view returns(uint256) {
        return wineProductionRate(msg.sender);
    }
    function referrals(address _player) public view returns (address) {
        return referralMap[_player];
    }
    function getGrapesToBuildWinery() public view returns(uint256){
        return GRAPES_TO_BUILD_WINERY;
    }
    function getMyWine() public view returns(uint256){
        return wineProductionRate(msg.sender);
    }
    function marketGrapes() public view returns(uint256) {
        return MARKET_GRAPES;
    }
    function transferWalletOwnership(address _newOwner) external {
        require(msg.sender == ceoAddress);

        require(_newOwner != address(0));

        ceoWallet = _newOwner;
    }
    function landMultiplier(address _player) public view returns(uint256) {
        return landMultipliers[_player];
    }
    function getGrapesSinceLastHarvest(address _player) public view returns(uint256) {
        uint256 secondsPassed = SafeMath.sub(now, lastHarvest(_player));
        return SafeMath.add(SafeMath.mul(secondsPassed, SafeMath.div(getMyLandMultiplier(), 1)), SafeMath.div(purchasedGrapes(_player), 1));
    }
    function getMyVines() public view returns(uint256) {
        return vines[msg.sender];
    }
    function wineProductionRate(address _player) public view returns(uint256) {
        return wineProductionRates[_player];
    }
    function addFreeVineyard(address _newPlayer) public {
        require(initialized);
        require(msg.sender == ceoAddress);

        require(playerVineyards[_newPlayer] == 0);

        _addFreeVineyard(_newPlayer);
    }
    function _addFreeVineyard(address _newPlayer) internal {
        playerVineyards[_newPlayer] = STARTING_VINES;
        playerLastHarvest[_newPlayer] = now;
        playerLandMultiplier[_newPlayer] = 200;
        playerWineProductionRate[_newPlayer] = 1;
        playerGrapesToSell[_newPlayer] = 1000;
        playerGrapesToBuy[_newPlayer] = 0;
    }
    function sellGrapes() external {
        require(initialized);

        uint256 grapesToSell = getMyGrapes(msg.sender);
        uint256 maxGrapesToSell = SafeMath.min(grapesToSell, MARKET_GRAPES);
        uint256 grapePrice = calculateGrapeSell(maxGrapesToSell);
        uint256 ethToSend = SafeMath.div(SafeMath.mul(grapePrice, MAX_SAFE_UINT256), SafeMath.add(MAX_SAFE_UINT256, grapePrice));

        balances[msg.sender] = SafeMath.sub(balances[msg.sender], maxGrapesToSell);
        lastHarvest[msg.sender] = now;

        MARKET_GRAPES = SafeMath.add(MARKET_GRAPES, maxGrapesToSell);

        ceoWallet.transfer(ethToSend);

        msg.sender.transfer(SafeMath.sub(grapePrice, ethToSend));
    }
    function getMyGrapes(address _player) internal view returns (uint256) {
        return GrapevineFarmerCoreInterface(LAND_ADDRESS).getMyGrapes(_player);
    }
    function SafeMath.div(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function assert(bool assertion) internal {
        if (!assertion) {
            throw;
        }
    }
    function MAX_SAFE_UINT256() internal pure returns (uint256) {
        return 2**256 - 1;
    }
    function getFreeVines() public {
        require(initialized);

        address _player = msg.sender;
        require(vineyardVines(_player) == 0);

        _initializePlayer(_player);
    }
    function _initializePlayer(address _player) internal {
        lastHarvest[_player] = now;
        vineyardVines[_player] = STARTING_VINES;
        vineyardReplantCount[_player] = 1;
        vineyardReplantIntervalCount[_player] = WINEYARD_REDUCTION_INTERVAL_COUNT_INITIAL;
        vineyardReplantIntervalCountMax[_player] = WINEYARD_REDUCTION_INTERVAL_COUNT_MAX;
        vineyardReplantIntervalCountMin[_player] = WINEYARD_REDUCTION_INTERVAL_COUNT_MIN;
    }
    function wineInCellar(address _player) public view returns(uint256) {
        return balances[_player];
    }
}

