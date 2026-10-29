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

contract AlienFarmer {
    event onBuyEggs(address indexed sender, uint256 eggsBought, uint256 value);
    event onAlienHatched(address indexed sender, address[] referrals, uint256 newAliens);
    event onSellEggs(address indexed sender, bool hasEggs, uint256 eggsBought3);
    uint256 public EGGS_TO_HATCH_1ALIEN=86400;
    uint256 public STARTING_ALIEN=300;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryAlien;
    mapping (address => uint256) public claimedEggs;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketEggs;

    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,eth),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(contractBalance,eth),EGGS_TO_HATCH_1ALIEN)));
    }
    function sellEggs() public{
        require(initialized);
        uint256 hasEggs=getMyEggs();
        uint256 eggValue=calculateEggSell(hasEggs);
        uint256 fee=devFee(eggValue);

        uint256 eggsBought=SafeMath.sub(eggValue,fee);
        uint256 eggsBought2=SafeMath.div(eggsBought,4);
        uint256 eggsBought3=SafeMath.add(eggsBought,eggsBought2);

        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        marketEggs=SafeMath.add(marketEggs,hasEggs);

        ceoAddress.transfer(fee);
        msg.sender.transfer(eggsBought3);

        emit onSellEggs(msg.sender, hasEggs, eggsBought3);
    }
    function getMyEggs() public view returns(uint256){
        return SafeMath.add(getEggsSinceLastHatch(msg.sender),claimedEggs[msg.sender]);
    }
    function seedMarket(uint256 eggs) public payable{
        require(marketEggs==0);
        initialized=true;
        marketEggs=eggs;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function hatchEggs(address ref) public{
        require(initialized);
        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender){
            referrals[msg.sender]=ref;
        }
        uint256 eggsUsed=getMyEggs();
        uint256 newAliens=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1ALIEN);
        hatcheryAlien[msg.sender]=SafeMath.add(hatcheryAlien[msg.sender],newAliens);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));

        marketEggs=SafeMath.add(marketEggs,SafeMath.div(eggsUsed,10));
        emit onAlienHatched(msg.sender,referrals[msg.sender],newAliens);
    }
    function setFreeAlien(uint16 _freeAlien) public{
        require(msg.sender==ceoAddress);
        require(_freeAlien>=10);
        STARTING_ALIEN=_freeAlien;
    }
    function buyEggs() public payable{
        require(initialized);
        uint256 eggsBought=calculateEggBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        eggsBought=SafeMath.sub(eggsBought,devFee(eggsBought));
        ceoAddress.transfer(devFee(msg.value));
        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],eggsBought);
        emit onBuyEggs(msg.sender,eggsBought,msg.value);
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,this.balance);
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eggs, SafeMath.sub(PSN,PSNH)),SafeMath.add(PSN,PSNH));
    }
    function getMyAlien() public view returns(uint256){
        return hatcheryAlien[msg.sender];
    }
    function getEggsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(EGGS_TO_HATCH_1ALIEN,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryAlien[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function getFreeAlien() public{
        require(initialized);
        require(hatcheryAlien[msg.sender]==0);
        lastHatch[msg.sender]=now;
        hatcheryAlien[msg.sender]=STARTING_ALIEN;
    }
}

