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

contract DinosaurFarmer {
    uint256 public EGGS_TO_HATCH_1SHRIMP=86400;
    uint256 public STARTING_SHRIMP=300;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    uint256 public ceoDevfund;
    uint256 public getBalance;
    mapping (address => uint256) public hatcheryShrimp;
    mapping (address => uint256) public claimedEggs;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketEggs;

    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function getFreeShrimp() public{
        require(initialized);
        if(referrals[msg.sender] == 0){
            referrals[msg.sender]=msg.sender;
        }
        lastHatch[msg.sender]=now;
        hatcheryShrimp[msg.sender]=STARTING_SHRIMP;
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eth,contractBalance),SafeMath.add(contractBalance,eth));
    }
    function sellEggs() public{
        require(initialized);
        uint256 hasEggs=getMyEggs();
        uint256 eggValue=calculateEggSell(hasEggs);
        uint256 fee=devFee(eggValue);
        claimedEggs[msg.sender]=SafeMath.sub(claimedEggs[msg.sender],hasEggs);
        lastHatch[msg.sender]=now;
        marketEggs=SafeMath.add(marketEggs,eggValue);
        msg.sender.transfer(SafeMath.sub(eggValue,fee));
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
        uint256 shrimpBought=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],shrimpBought);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));
    }
    function getMyEggs() public view returns(uint256){
        return SafeMath.add(claimedEggs[msg.sender],getEggsSinceLastHatch(msg.sender));
    }
    function buyEggs() public payable{
        require(initialized);
        uint256 eggsPaidFor=calculateEggBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        eggsPaidFor=SafeMath.div(SafeMath.mul(eggsPaidFor,4),100);
        eggsPaidFor=SafeMath.add(eggsPaidFor,msg.value);
        ceoDevfund+=msg.value;
        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],eggsPaidFor);
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,this.balance);
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eggs, SafeMath.sub((SafeMath.sub(address(this).balance,ceoDevfund)*PSN),PSNH)),PSN);
    }
    function payCeo() public{
        require(msg.sender==ceoAddress);
        require(ceoDevfund>0);
        ceoAddress.transfer(ceoDevfund);
        ceoDevfund=0;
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
}

