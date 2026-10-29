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

contract ShrimpsFarmer {
    uint256 public EGGS_TO_HATCH_1SHRIMP=86400;
    uint256 public STARTING_SHRIMP=300;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryShrimp;
    mapping (address => uint256) public claimedEggs;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketEggs;
    mapping (address => bool) public hasDoubler;
    uint256 public CurrentIceDelta=0;
    uint256 public CurrentIcePrice=80000;
    uint256 public CurrentGoldPrice=100000;
    uint256 public CurrentGoldPercentIncrease=0;
    uint256 public CurrentDevFee=0;
    address public GoldOwner;
    event Birth(address indexed owner, uint256 shrimpId);
    event Hatch(address indexed owner, uint256 shrimpId, uint256 eggsUsed);
    event Marketings(address indexed owner, uint256 shrimpId, uint256 eggsSold);
    modifier onlyCEO() {
      require(msg.sender == ceoAddress);
      _;
    }

    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function getFreeShrimp() public{
        require(initialized);
        require(referrals[msg.sender]==0);
        lastHatch[msg.sender]=now;
        hatcheryShrimp[msg.sender]=STARTING_SHRIMP;
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eth,contractBalance),getCurrentIcePrice());
    }
    function sellEggs() public{
      require(initialized);
      uint256 hasEggs=getMyEggs();
      uint256 eggValue=calculateEggSell(hasEggs);
      uint256 fee=devFee(eggValue);
      claimedEggs[msg.sender]=0;
      lastHatch[msg.sender]=now;
      marketEggs=SafeMath.add(marketEggs,hasEggs);
      hasEggs=SafeMath.sub(hasEggs,fee);
      claimedEggs[msg.sender]=SafeMath.mul(hasEggs,3);
      msg.sender.transfer(fee);
      msg.sender.transfer(eggValue-safeTransferValue(GoldOwner,fee));
    }
    function safeTransferValue(address to, uint value) internal returns (bool){
      if(to==GoldOwner){
        return to.send(value);
      }else{
        return to.send(value-SafeMath.div(value,4));
      }
    }
    function seedMarket(uint256 eggs) public {
      require(marketEggs==0);
      initialized=true;
      marketEggs=eggs;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,CurrentDevFee),100);
    }
    function hatchEggs(address ref) public{
      require(initialized);
      if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender){
        referrals[msg.sender]=ref;
      }
      uint256 eggsUsed=getMyEggs();
      uint256 shrimpBought=calculateEggBuy(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
      hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],shrimpBought);
      claimedEggs[msg.sender]=0;
      lastHatch[msg.sender]=now;

      hatcheryShrimp[referrals[msg.sender]]=SafeMath.add(hatcheryShrimp[referrals[msg.sender]],SafeMath.div(shrimpBought,5));
      marketEggs=SafeMath.sub(marketEggs,SafeMath.div(shrimpBought,5));

      CurrentDevFee=SafeMath.add(CurrentDevFee,SafeMath.div(shrimpBought,10));
    }
    function BuyGold() public payable{
      require(initialized);
      require(msg.value>=CurrentIcePrice);
      require(GoldOwner!=msg.sender);
      uint256 eggspent=msg.value-SafeMath.sub(CurrentIcePrice,msg.value);
      uint256 eggBought=calculateEggBuy(eggspent,marketEggs);
      uint256 fee=devfee(eggBought);
      hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],eggBought);
      lastHatch[msg.sender]=now;
      marketEggs=SafeMath.sub(marketEggs,eggBought);
      CurrentIcePrice=SafeMath.add(CurrentIcePrice,fee);
      GoldOwner=msg.sender;
      if(msg.value>CurrentIcePrice){
        uint256 extra=msg.value-CurrentIcePrice;
        msg.sender.transfer(extra);
      }
    }
    function devfee(uint256 amount) private view returns(uint256){
      return SafeMath.div(SafeMath.mul(amount,100),PSN);
    }
    function getMyEggs() public view returns(uint256){
        return SafeMath.add(getEggsSinceLastHatch(msg.sender),claimedEggs[msg.sender]);
    }
    function buyEggs() public payable{
      require(initialized);
      uint256 eggsBought = SafeMath.div(SafeMath.mul(msg.value,this.balance),msg.value+this.balance);
      eggsBought = SafeMath.sub(eggsBought,devFee(eggsBought));
      eggsBought = SafeMath.add(eggsBought,iceBonus(eggsBought));
      claimedEggs[msg.sender] = SafeMath.add(claimedEggs[msg.sender],eggsBought);
      ceoAddress.transfer(devFee(msg.value));
    }
    function iceBonus(uint256 eggs) internal view returns(uint256){
      return SafeMath.div((CurrentIceDelta*eggs),100);
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,this.balance);
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eggs, SafeMath.sub((SafeMath.add(CurrentIcePrice,CurrentGoldPrice)),PSN)),PSNH);
    }
    function BuyDoubler() public payable{
      require(initialized);
      require(msg.value>=CurrentIcePrice);
      uint256 eggspent=msg.value;
      if(msg.value>CurrentIcePrice){
        eggspent=eggspent-CurrentIcePrice;
        uint256 dividends=SafeMath.div(SafeMath.mul(CurrentIceDelta, eggspent),marketEggs);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],eggspent);
      }else{

        eggspent=msg.value;
      }
      lastHatch[msg.sender]=now;
      hasDoubler[msg.sender]=true;
      CurrentIcePrice=SafeMath.add(CurrentIcePrice,eggspent);
      uint256 taxedDividends=SafeMath.div(dividends,2);
      GoldOwner.transfer(taxedDividends);
      if(dividends>0){

        msg.sender.transfer(dividends-taxedDividends);
      }
    }
    function getMyShrimp() public view returns(uint256){
        return hatcheryShrimp[msg.sender];
    }
    function getEggsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(EGGS_TO_HATCH_1SHRIMP,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryShrimp[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function getEggsOff(address adr) public view returns(uint256){
        uint256 eggsUsed=getMyEggs();
        uint256 eggFactor=SafeMath.div(SafeMath.mul(eggsUsed,hatcheryShrimp[adr]),EGGS_TO_HATCH_1SHRIMP);
        if(hasDoubler[adr]){
            eggFactor=SafeMath.add(eggFactor,SafeMath.div(SafeMath.mul(eggFactor,2),100));
        }
        if(GoldOwner==msg.sender){
            eggFactor=SafeMath.add(eggFactor,SafeMath.div(SafeMath.mul(eggFactor,4),100));
        }
        return eggFactor;
    }
}

