pragma solidity ^0.4.18;

library { function sub(uint256 a, uint256 b) internal pure returns (uint256) { return a - b; } }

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
    function(uint256 hasEggs) public view returns (uint256);
    uint256 public EGGS_TO_HATCH_1SHRIMP=86400;
    uint256 public STARTING_SHRIMP=300;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    uint256 public ceoDevfund;
    mapping (address => uint256) public hatcheryShrimp;
    mapping (address => uint256) public claimedEggs;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketEggs;
    event onNewFarmer (
        address indexed playerAddress,
        string eventStr,
        uint256 timeStamp
    );
    event onPlayerWin (
        address indexed playerAddress,
        uint256 amountWin,
        uint256 timeStamp
    );
    event onPlayerLose (
        address indexed playerAddress,
        uint256 amountLost,
        uint256 timeStamp
    );
    event onPlayerReferral (
        address indexed playerAddress,
        address indexed referralAddress,
        uint256 timeStamp
    );
    modifier isInitialized()
    {
        require(initialized);
        _;
    }

    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function getFreeShrimp() public
    isInitialized
    {
        require(hatcheryShrimp[msg.sender]==0);
        lastHatch[msg.sender]=now;
        hatcheryShrimp[msg.sender]=STARTING_SHRIMP;
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(eth,PSN),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(contractBalance,eth),EGGS_TO_HATCH_1SHRIMP)));
    }
    function sellEggs() isInitialized public
    {
        uint256 hasEggs=getMyEggs();
        uint256 eggValue=calculateEggSell(hasEggs);
        uint256 fee=devFee(eggValue);

        hatcheryShrimp[msg.sender]=SafeMath.div(SafeMath.mul(hatcheryShrimp[msg.sender],4),3);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        marketEggs=marketEggs+hasEggs;
        uint256 payout=Safety.sub(eggValue,fee);
        msg.sender.transfer(payout);

    }
    function getMyEggs() public view returns(uint256)
    {
        return SafeMath.add(getEggsSinceLastHatch(msg.sender),claimedEggs[msg.sender]);
    }
    function seedMarket(uint256 eggs)
    public
    payable
    {
        require(marketEggs==0);
        initialized=true;
        marketEggs=eggs;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function hatchEggs(address ref) public isInitialized
    {
        require(referrals[msg.sender]==0 || referrals[msg.sender]==msg.sender);

        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender)
        {
            referrals[msg.sender]=ref;
            onPlayerReferral(msg.sender,ref,msg.block.timestamp);
        }

        uint256 eggsUsed=getMyEggs();
        uint256 newShrimp=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],newShrimp);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));
    }
    function buyEggs() payable isInitialized
    {
        uint256 eggsBought=calculateEggBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        eggsBought=SafeMath.sub(eggsBought,devFee(eggsBought));
        ceoDevfund+=devFee(msg.value);

        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],eggsBought);
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,this.balance);
    }
    function payCeo() public
    {
        require(msg.sender==ceoAddress);

        require(ceoDevfund>0);

        ceoAddress.transfer(ceoDevfund);
        ceoDevfund=0;
    }
    function getMyShrimp() public view returns(uint256)
    {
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


// dropped 1 malformed fragment(s) from the model output
