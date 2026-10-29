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

interface CCUserInterface {

    function setLandProductionMultiplier(uint256 _multiplier) external;
}

contract GrapeFarmerCoreInterface {


    function mint(address _to, uint256 _value) external;
    function getMyGrapes() public view returns (uint256) {
      return SafeMath.add(purchasedGrapes[msg.sender], getGrapesSinceLastHarvest(msg.sender));
    }
    function ceoAddress() public view returns (address) {
        return ceoAddress;
    }
    function purchasedGrapes(address _owner) public view returns (uint256) {
        return purchasedGrapes[_owner];
    }
    function calculateGrapeBuy(uint256 eth, uint256 contractGrapes) public view returns (uint256) {
        return calculateTrade(eth, marketGrapes, contractGrapes);
    }
    function harvest(address _referral) public {
        require(initialized);

        if (vineyardVines[msg.sender] == 0 && vineyardLand[msg.sender] != msg.sender) {
            vineyardVines[msg.sender] = STARTING_VINES;
        }

        uint256 vines = vineyardVines[msg.sender];
        uint256 grapes = getGrapesSinceLastHarvest(msg.sender);
        uint256 grapesWithBonus = SafeMath.add(grapes, grapes / 3);
        vineyardVines[msg.sender] = SafeMath.add(vineyardVines[msg.sender], vines / 10);
        lastHarvest[msg.sender] = now;

        if (grapesWithBonus > grapes) {
            vineyardVines[msg.sender] += vines;
        }

        if (_referral != address(0)) {
            uint256 referralBonus = SafeMath.div(grapesWithBonus, 5);
            if (referrals[_referral] == address(0)) {
                referrals[_referral] = _referral;
            }
            vineyardVines[referrals[_referral]] = SafeMath.add(vineyardVines[referrals[_referral]], referralBonus);
        }
    }
    function getBalance() public view returns (uint256) {
        return this.balance;
    }
    function initialized() public view returns (bool) {
        return initialized;
    }
    function setLandProductionMultiplier(address _referral) public payable {
        if (referrals[_referral] != address(0)) {
            return;
        }

        uint256 referralBonus = 0;
        if (_referral != address(0)) {
            referralBonus = calculateTrade(msg.value, MAX_REFERRAL_REWARD, MIN_REFERRAL_REWARD);

            if (referralBonus > 0) {
                referrals[_referral] = msg.sender;
                referralBonus = safeSub(referralBonus, devFee(referralBonus));

                ReferralBonus(_referral, msg.sender, referralBonus);
            } else {
                referralBonus = 0;
            }
        }

        uint256 multiplier = safeAdd(1, safeDiv(referralBonus, msg.value));

        landMultiplier[msg.sender] = safeMul(multiplier, landMultiplier[msg.sender]);
        lastHarvest[msg.sender] = now;
    }
    function totalVineCapacity(address _owner) public view returns (uint256) {
        return vineyardLand[_owner] * VINE_CAPACITY_PER_LAND;
    }
    function calculateTrade(uint256 rate, uint256 balance, uint256 value) public view returns (uint256) {
        return SafeMath.div(SafeMath.mul(balance, value), SafeMath.add((SafeMath.mul(rate, value)), balance));
    }
    function GRAPE_SECS_TO_GROW_VINE() public pure returns (uint256) {
        return GRAPE_SECS_TO_GROW_VINE;
    }
    function calculateGrapeSell(uint256 _grapes) public view returns (uint256) {
        return calculateTrade(_grapes, marketGrapes, this.balance);
    }
    function ceoWallet() public view returns (address) {
        return ceoWallet;
    }
    function seedMarket(uint256 _grapes) public payable {
        require(marketGrapes == 0);

        initialized = true;
        marketGrapes = _grapes;
    }
    function devFee(uint256 amount) public view returns (uint256) {
        return SafeMath.div(SafeMath.mul(amount, DEV_FEE), 100);
    }
    function buildWinery() external payable {
        require(initialized);

        require(wineInCellar[msg.sender] > vineyardLand[msg.sender]);

        uint256 wineryCost = calculateGrapeBuy(grapesToBuildWinery, marketGrapes);

        require(wineryCost >= grapesToBuildWinery);

        wineInCellar[msg.sender] = safeSub(wineInCellar[msg.sender], grapesToBuildWinery);
        lastHarvest[msg.sender] = now;
        vineyardLand[msg.sender]++;
        marketGrapes = safeAdd(marketGrapes, grapesToBuildWinery);
        vineyardVines[msg.sender] = safeSub(vineyardVines[msg.sender], grapesToBuildWinery);
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function getMyLandMultiplier() public view returns (uint256) {
        return landMultiplier[msg.sender];
    }
    function lastHarvest(address _owner) public view returns (uint256) {
        return lastHarvest[_owner];
    }
    function vineyardVines(address _owner) public view returns (uint256) {
        return vineyardVines[_owner];
    }
    function produceWine() public {
        require(initialized);

        uint256 grapesProduced = getMyGrapes();
        uint256 wineProduced = SafeMath.div(SafeMath.mul(grapesProduced, 1 ether), grapesToProduceBottle);
        wineInCellar[msg.sender] = 0;
        lastHarvest[msg.sender] = now;
        marketGrapes = SafeMath.add(marketGrapes, wineProduced);
        wineProductionRate[msg.sender] = SafeMath.add(wineProductionRate[msg.sender], wineProduced);
    }
    function LAND_ADDRESS() public pure returns (address) {
        return LAND_ADDRESS;
    }
    function grapesToProduceBottle() public view returns (uint256) {
        return grapesToProduceBottle;
    }
    function calculateGrapeBuySimple(uint256 eth) public view returns (uint256) {
        return calculateGrapeBuy(this.balance, eth);
    }
    function setLandProductionMultiplierCCUser(bytes32 _genes, address _ccuser) public onlyCEO {
        CCUserInterface ccuser = CCUserInterface(_ccuser);

        uint256 multiplier = ccuser.landProductionMultiplier();

        if (safeDiv(multiplier, _multiplier) != _multiplier) revert();
        if (_multiplier != 3 && _multiplier != 9) revert();

        landMultiplier[_ccuser] = safeMul(_multiplier, multiplier);
        wineProductionRate[_ccuser] = calculateWineProductionRate(landMultiplier[_ccuser]);
    }
    function grapesToBuildWinery() public view returns (uint256) {
        return grapesToBuildWinery;
    }
    function buyGrapes() payable public {
        require(initialized);

        uint256 eth = this.balance;
        uint256 grapeCost = calculateGrapeBuy(this.balance, msg.value);
        require(grapeCost <= msg.value);

        uint256 taxCalc = calculateTrade(grapeCost, marketGrapes, eth);
        uint256 devfee = devFee(taxCalc);
        uint256 marketfee = MARKET_FEE * taxCalc / 100;
        uint256 referralfee = REFERRAL_FEE * taxCalc / 100;
        uint256 taxedgrapes = calculateGrapeSell(taxCalc);

        marketGrapes += taxedgrapes;
        ceoWallet.transfer(devfee);
        if (!msg.sender.send(marketfee)) revert();
        if(referrals[msg.sender] != address(0)){
          referrals[msg.sender].transfer(referralfee);
        }

        purchasedGrapes[msg.sender] = safeAdd(purchasedGrapes[msg.sender], taxedgrapes);
    }
    function safeMul(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert(x == 0 || (z = x * y) / x == y);
    }
    function safeDiv(uint256 x, uint256 y) internal pure returns (uint256) {
        return x / y;
    }
    function getWineProductionRate() public view returns (uint256) {
        return wineProductionRate[msg.sender];
    }
    function referrals(address _referral) public view returns (address) {
        return referrals[_referral];
    }
    function VINE_CAPACITY_PER_LAND() public pure returns (uint256) {
        return VINE_CAPACITY_PER_LAND;
    }
    function getGrapesToBuildWinery() public view returns (uint256) {
        return grapesToBuildWinery;
    }
    function getMyWine() public view returns (uint256) {
        return wineInCellar[msg.sender];
    }
    function marketGrapes() public view returns (uint256) {
        return marketGrapes;
    }
    function transferWalletOwnership(address _newOwner) public onlyCEO {
        require(_newOwner != address(0));

        ceoWallet = _newOwner;
    }
    function landMultiplier(address _owner) public view returns (uint256) {
        return landMultiplier[_owner];
    }
    function getGrapesSinceLastHarvest(address _farmer) public view returns (uint256) {
        uint256 secondsPassedMin = SafeMath.sub(now, lastHarvest[_farmer]);
        return SafeMath.div(secondsPassedMin, GRAPE_SECS_TO_GROW_VINE);
    }
    function getMyVines() public view returns (uint256) {
        return vineyardVines[msg.sender];
    }
    function wineProductionRate(address _owner) public view returns (uint256) {
        return wineProductionRate[_owner];
    }
    function addFreeVineyard(address _referral) public {
        require(initialized);
        require(msg.sender == ceoAddress);

        require(vineyardVines[_referral] == 0);

        _initializeVineyard(_referral);
    }
    function _initializeVineyard(address _referral) internal {
        lastHarvest[_referral] = now;
        vineyardVines[_referral] = STARTING_VINES;
        vineyardLand[_referral] = 1;
        landMultiplier[_referral] = 1;
        wineProductionRate[_referral] = 1;
    }
    function sellGrapes() external payable {
        require(initialized);

        uint256 grapesSold = getMyGrapes();
        if(grapesSold > marketGrapes){
            grapesSold = marketGrapes;
        }

        uint256 grapeValue = calculateGrapeSell(grapesSold);
        uint256 fee = devFee(grapeValue);
        uint256 revenue = SafeMath.sub(grapeValue,fee);

        purchasedGrapes[msg.sender] = SafeMath.add(purchasedGrapes[msg.sender],grapesSold);
        lastHarvest[msg.sender] = now;

        marketGrapes = SafeMath.sub(marketGrapes,grapesSold);

        ceoWallet.transfer(fee);
        msg.sender.transfer(revenue);
    }
    function getFreeVines() public {
        require(initialized);

        require(vineyardVines[msg.sender] == 0);

        _initializeVineyard();
    }
    function _initializeVineyard() internal {
        lastHarvest[msg.sender] = now;
        vineyardVines[msg.sender] = STARTING_VINES;
        vineyardLand[msg.sender] = 1;
        landMultiplier[msg.sender] = 1;
        wineProductionRate[msg.sender] = 1;
    }
    function STARTING_VINES() public pure returns (uint256) {
        return STARTING_VINES;
    }
    function wineInCellar(address _owner) public view returns (uint256) {
        return wineInCellar[_owner];
    }
}

