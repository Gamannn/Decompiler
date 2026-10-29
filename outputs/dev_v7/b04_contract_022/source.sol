pragma solidity ^0.4.18;

contract DinosaurFarmerTokenInterface {

    function balanceOf(address _owner) external constant returns (uint256);
    function transfer(address _to, uint256 _value) external returns (bool);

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

contract DinosaurFarmer {
    DinosaurFarmerTokenInterface public tokenContract;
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
    uint256 public getBalance;
    uint256 public getContractDividends;
    event onNewSauron(
        uint256 timeTime,
        address indexed player,
        uint256 eggsBought,
        uint256 shrimpBought,
        uint256 newSauronCount
    );
    event onSauronSell(
        uint256 timeTime,
        address indexed player,
        uint256 sauronSold,
        uint256 eggValue
    );
    event onReinvest(
        uint256 timeTime,
        address indexed player,
        uint256 eggAmount
    );
    event onWithdraw(
        uint256 timeTime,
        address indexed player,
        uint256 ethWithdrawn
    );
    event onHatching(
        uint256 timeTime,
        address indexed player,
        uint256 sauronUsed,
        uint256 eggReceived
    );
    modifier isInitialized()
    {
        require(initialized);
        _;
    }

    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(eth,PSN),SafeMath.add(PSNH,SafeMath.div(contractBalance,EGGS_TO_HATCH_1SHRIMP)));
    }
    function sellEggs() isInitialized public
    {
        uint256 hasEggs=getMyEggs();
        uint256 eggValue=calculateEggSell(hasEggs);
        uint256 fee=devFee(eggValue);

        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        marketEggs=SafeMath.add(marketEggs,hasEggs);

        reinvest();

        tokenContract.transfer(ceoAddress,fee);

        tokenContract.transfer(msg.sender,SafeMath.sub(eggValue,fee));
    }
    function seedMarket(uint256 eggsUsed) public
    {
        require(marketEggs==0);
        require(msg.sender==ceoAddress);
        initialized=true;
        marketEggs=eggsUsed;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,4),100);
    }
    function hatchEggs(address ref) public isInitialized
    {
        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender){
            referrals[msg.sender]=ref;
        }

        uint256 eggsUsed=getMyEggs();
        uint256 newShrimps=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],newShrimps);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));

        marketEggs=SafeMath.add(marketEggs,SafeMath.div(eggsUsed,10));
    }
    function getMyEggs() public view returns(uint256)
    {
        return SafeMath.add(claimedEggs[msg.sender],getEggsSinceLastHatch(msg.sender));
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256)
    {
        return calculateEggBuy(eth,SafeMath.div(SafeMath.mul(eth,10000),getBalance));
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(eggs,PSN),SafeMath.add(PSNH,SafeMath.div(SafeMath.mul(eggs,EGGS_TO_HATCH_1SHRIMP),hatcheryShrimp[0])));
    }
    function tokenFallback(address _from, uint256 _value, bytes _data) public returns (bool)
    {
        require(msg.sender==address(tokenContract));
        require(initialized);
        reinvest();
        uint256 eggsBought=calculateEggBuy(_value,SafeMath.sub(getBalance(),SafeMath.div(SafeMath.mul(_value,PSN),PSNH)));
        getBalance=SafeMath.add(getBalance(),SafeMath.div(SafeMath.mul(_value,PSN),PSNH));
        claimedEggs[_from]=SafeMath.add(claimedEggs[_from],eggsBought);
        return true;
    }
    function getMyShrimp() public view returns(uint256)
    {
        return hatcheryShrimp[msg.sender];
    }
    function getEggsSinceLastHatch(address adr) public view returns(uint256)
    {
        uint256 secondsPassed=min(EGGS_TO_HATCH_1SHRIMP,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryShrimp[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256)
    {
        return a < b ? a : b;
    }
    function reinvest()
    isInitialized()
    public
    {
        if(tokenContract.balanceOf(this)>1){
            tokenContract.transfer(ceoAddress,tokenContract.balanceOf(this));
        }
    }
    function() payable public
    {

    }
}

