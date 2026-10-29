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

contract ShroomFarmer {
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
    uint256 public CurrentIcePrice=0.0005 ether;
    uint256 public CurrentGoldPrice=0.00001 ether;
    uint256 public CurrentGoldPercentIncrease=100;
    uint256 public CurrentDevFee=0;
    address public GoldOwner;
    event onBuyEvent(
        address indexed customerAddress,
        uint256 eggsBought,
        uint256 ethEarned,
        uint256 taxPaid,
        address indexed referredBy
    );
    event onSellEvent(
        address indexed customerAddress,
        uint256 eggsSold,
        uint256 ethEarned
    );
    event onHatchEvent(
      address indexed customerAddress,
      uint256 shrimpHatched
    );
    event onReferral(
      address indexed referrer,
      address indexed referral,
      uint256 amount
    );
    event onDoubler(
      address indexed customerAddress,
      uint256 timeOfPurchase
    );
    modifier onlyCeo() {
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
        require(hatcheryShrimp[msg.sender]==0);
        lastHatch[msg.sender]=now;
        hatcheryShrimp[msg.sender]=STARTING_SHRIMP;
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketEggs);
    }
    function sellEggs() public{
        require(initialized);
        uint256 hasEggs=getMyEggs();
        uint256 eggValue=calculateEggSell(hasEggs);
        uint256 fee=devFee(eggValue);

        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;
        marketEggs=SafeMath.add(marketEggs,hasEggs);
        hatcheryShrimp[msg.sender]=SafeMath.sub(hatcheryShrimp[msg.sender],fee);
        ceoAddress.transfer(fee);
        msg.sender.transfer(SafeMath.sub(eggValue,fee));
    }
    function seedMarket(uint256 eggs) public payable{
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
        uint256 newShrimp=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],newShrimp);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));

        marketEggs=SafeMath.add(marketEggs,SafeMath.div(eggsUsed,10));
    }
    function BuyGold() public payable{
      require(initialized);
      require(msg.value>=CurrentGoldPrice);
      require(GoldOwner!=msg.sender);

      uint256 goldBought=0;
      uint256 refund=0;

      if(msg.value>CurrentGoldPrice){
        goldBought=msg.value-CurrentGoldPrice;
        goldBought=calculateTrade(goldBought,CurrentGoldPrice,marketEggs);
      }else{
        goldBought=msg.value;
      }

      claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],getMyEggs());
      lastHatch[msg.sender]=now;

      claimedEggs[GoldOwner]=SafeMath.add(claimedEggs[GoldOwner],getMyEggs());
      lastHatch[GoldOwner]=now;

      CurrentGoldPrice=SafeMath.sub(SafeMath.div(SafeMath.mul(CurrentGoldPrice,CurrentGoldPercentIncrease),100),CurrentDevFee);

      GoldOwner=msg.sender;

      goldBought=goldBought-SafeMath.div(SafeMath.mul(goldBought,CurrentDevFee),100);
      msg.sender.transfer(goldBought);

      if(referrals[msg.sender]!=0x0000000000000000000000000000000000000000){

        referrals[msg.sender].transfer((SafeMath.div(SafeMath.mul(goldBought,CurrentDevFee),100)));
      }

      if(goldBought>0){
        msg.sender.transfer(goldBought);
      }
    }
    function getMyEggs() public view returns(uint256){
        address _callerAddress=msg.sender;
        uint256 _eggs=claimedEggs[_callerAddress]+getEggsSinceLastHatch(_callerAddress);
        if(hasDoubler[_callerAddress])
        {
          _eggs=SafeMath.mul(_eggs,2);
        }
        if(GoldOwner==msg.sender)
        {
          _eggs=SafeMath.mul(_eggs,4);
        }
        return _eggs;
    }
    function buyEggs() public payable{
        require(initialized);
        uint256 _eggsBought=calculateEggBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        uint256 _taxedETH=_eggsBought/SafeMath.div(PSN,PSNH);

        uint256 _devfee=devFee(_taxedETH);
        ceoAddress.transfer(_devfee);
        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],_eggsBought);
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,this.balance);
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return calculateTrade(eggs,marketEggs,this.balance);
    }
    function BuyDoubler() public payable{
      require(initialized);
      uint256 iceValue=msg.value;
      require(iceValue>=CurrentIcePrice);

      uint256 excess=0;
      if(iceValue>CurrentIcePrice){
        excess=iceValue-CurrentIcePrice;
        iceValue=CurrentIcePrice;
      }

      uint256 eggsUsed=getMyEggs();
      uint256 newEggs=SafeMath.add(eggsUsed, eggsUsed);
      if(hasDoubler[msg.sender]){
        newEggs=SafeMath.div(newEggs,2);
      }
      claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],newEggs);
      lastHatch[msg.sender]=now;
      hasDoubler[msg.sender]=true;
      CurrentIceDelta+=CurrentIcePrice;
      GoldOwner.transfer(devShare(iceValue));
      if(excess>0){
        msg.sender.transfer(excess);
      }
    }
    function devShare(uint256 amount) internal view returns(uint256){
      return SafeMath.div(SafeMath.mul(amount,CurrentDevFee),100);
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
        return SafeMath.add(claimedEggs[adr],getEggsSinceLastHatch(adr));
    }
}

