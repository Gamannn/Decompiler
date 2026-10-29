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
    function () external returns (uint256);
    uint256;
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
    uint256 public CurrentIcePrice=0.001 ether;
    uint256 public CurrentGoldPrice=0.001 ether;
    uint256 public CurrentGoldPercentIncrease=0;
    uint256 public CurrentDevFee=0;
    address public GoldOwner;
    event onNewPlayer(address playerAddress);
    event onReferralPurchase(
        address indexed customerAddress,
        address indexed referredBy,
        uint256 timestamp,
        uint256 amount,
        uint256 newDividends
    );
    event onWithdraw(
        address playerAddress,
        uint256 ethereumAmount
    );
    event onHatchingOfShrimps(
        address playerAddress,
        uint256 shrimpBought,
        uint256 eggsUsed,
        uint256 shrimpHatched
    );
    event onIncome(
        address playerAddress,
        uint256 incomeType,
        uint256 amount
    );
    modifier onlyTokenHolders()
    {
        require(myTokens()>0);
        _;
    }
    modifier onlyPlayers()
    {
        require(myShrimp()>0);
        _;
    }
    modifier onlyUnicorns()
    {
        require(myShrimp()>=1000);
        _;
    }
    modifier onlyOwners()
    {
        require(msg.sender==GoldOwner);
        _;
    }
    modifier onlyCeo()
    {
        require(msg.sender==ceoAddress);
        _;
    }
    modifier onlyInitialized()
    {
        require(initialized);
        _;
    }
    modifier onlyNotInitialized()
    {
        require(!initialized);
        _;
    }

    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function getFreeShrimp()
    onlyCeo()
    public
    {
        require(hatcheryShrimp[msg.sender]==0);
        lastHatch[msg.sender]=now;
        hatcheryShrimp[msg.sender]=STARTING_SHRIMP;
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256)
    {
        return calculateTrade(eth,contractBalance,marketEggs);
    }
    function sellEggs() public
    onlyInitialized
    {
        uint256 hasEggs=getMyEggs();
        uint256 eggValue=calculateEggSell(hasEggs);
        uint256 fee=devFee(eggValue);

        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;
        marketEggs=SafeMath.add(marketEggs,hasEggs);

        hatcheryShrimp[msg.sender]=SafeMath.sub(hatcheryShrimp[msg.sender],3);

        if(GoldOwner!=msg.sender)
        {
            hatcheryShrimp[msg.sender]=SafeMath.sub(hatcheryShrimp[msg.sender],2);
        }

        ceoAddress.transfer(fee);

        msg.sender.transfer(SafeMath.sub(eggValue,fee));
    }
    function seedMarket(uint256 eggs)
    public
    payable
    onlyNotInitialized
    {
        initialized=true;
        marketEggs=eggs;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,CurrentDevFee),100);
    }
    function hatchEggs(address ref) public
    onlyInitialized
    {
        require(referrals[msg.sender]==0 || referrals[msg.sender]==msg.sender);

        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender)
        {
            referrals[msg.sender]=ref;
        }

        uint256 eggsUsed=getMyEggs();
        uint256 newShrimps=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],newShrimps);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        if(hasDoubler[referrals[msg.sender]]){
            newShrimps=SafeMath.mul(newShrimps,2);
        }

        if(msg.sender==GoldOwner){
            newShrimps=SafeMath.mul(newShrimps,4);
        }

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));
        marketEggs=SafeMath.add(marketEggs,SafeMath.div(eggsUsed,10));

        emit onHatchingOfShrimps(msg.sender,newShrimps,eggsUsed,newShrimps);
    }
    function BuyGold()
    public
    payable
    onlyInitialized
    {
        require(msg.value>=CurrentGoldPrice);

        require(msg.sender!=GoldOwner);

        uint256 eggs_bought=0;
        uint256 tax=0;
        if(msg.value>CurrentGoldPrice){
            tax=msg.value-CurrentGoldPrice;
            eggs_bought=SafeMath.sub(SafeMath.div(multiply(msg.value,PSN),PSNH),EGGS_TO_HATCH_1SHRIMP);
        }else{

            eggs_bought=SafeMath.div(multiply(msg.value,PSN),PSNH);
        }

        uint256 dividends=GatherDividends(msg.sender);
        claimedEggs[msg.sender]=claimedEggs[msg.sender]+dividends;
        lastHatch[msg.sender]=now;

        uint256 taxed_eggs=eggs_bought;

        if(hasDoubler[GoldOwner])
        {
            taxed_eggs=SafeMath.add(taxed_eggs,SafeMath.div(multiply(tax,2),PSNH));
        }

        if(msg.sender==GoldOwner)
        {
            taxed_eggs=SafeMath.add(taxed_eggs,SafeMath.div(multiply(tax,4),PSNH));
        }

        CurrentGoldPrice=SafeMath.add(CurrentGoldPrice,tax);
        GoldOwner=msg.sender;
        GoldOwner.transfer(dividends);
        if(tax>0)
        {
            msg.sender.transfer(tax);
        }
    }
    function multiply(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        require(a == 0 || c / a == b);
        return c;
    }
    function getMyEggs() public view returns(uint256)
    {
        address _customerAddress=msg.sender;
        uint256 _eggsEarned=myEggsEarned(_customerAddress);
        uint256 _eggsHave=claimedEggs[_customerAddress];
        uint256 _eggsWouldBe=_eggsHave+_eggsEarned;
        if(hasDoubler[msg.sender]==true)
        {
            _eggsWouldBe=SafeMath.add(_eggsWouldBe,_eggsEarned*2);
        }
        if(GoldOwner==msg.sender)
        {
            _eggsWouldBe=SafeMath.add(_eggsWouldBe,_eggsEarned*4);
        }
        return _eggsWouldBe;
    }
    function myEggsEarned(address _customerAddress) internal view returns(uint256)
    {
        uint256 secondsPassed=min(EGGS_TO_HATCH_1SHRIMP,SafeMath.sub(now,lastHatch[_customerAddress]));
        return SafeMath.mul(secondsPassed,hatcheryShrimp[_customerAddress]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function buyEggs() public payable
    onlyInitialized
    {
        purchaseEggs(msg.value);
    }
    function purchaseEggs(uint256 _incomingEthereum) private
    {

        uint256 _eggsBought=calculateEggBuy(_incomingEthereum,SafeMath.sub(this.balance,_incomingEthereum));

        uint256 _dividends=SafeMath.div(SafeMath.mul(_eggsBought,CurrentDevFee),100);

        ceoAddress.transfer(_dividends);

        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],_eggsBought);
    }
    function calculateEggBuySimple(uint256 eth)
    public
    view
    returns(uint256)
    {
        return calculateEggBuy(eth,this.balance);
    }
    function calculateEggSell(uint256 eggs)
    public
    view
    returns(uint256)
    {
        return calculateTrade(eggs,marketEggs,this.balance);
    }
    function BuyDoubler()
    onlyCeo()
    payable
    public
    {
        require(msg.value>=CurrentIceDelta);

        uint256 additionalEth=0;

        if(msg.value>CurrentIceDelta)
        {
            additionalEth=msg.value-CurrentIceDelta;
            CurrentIceDelta+=additionalEth;
        }
        else
        {
            CurrentIceDelta=0;
        }

        uint256 eggsBought=calculateEggBuy(additionalEth,SafeMath.add(marketEggs,additionalEth));

        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],eggsBought);

        lastHatch[msg.sender]=now;

        hasDoubler[msg.sender]=true;

        CurrentIceDelta+=CurrentIcePrice;

        ceoAddress.transfer(devFees(eggsBought));

        if(additionalEth>0)
        msg.sender.transfer(additionalEth);
    }
    function devFees(uint256 _eggs) internal view returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(_eggs,CurrentDevFee),100);
    }
    function myShrimp()
    public
    view
    returns(uint256)
    {
        return hatcheryShrimp[msg.sender];
    }
    function getEggsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(EGGS_TO_HATCH_1SHRIMP,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryShrimp[adr]);
    }
    function getEggsOff(address adr) public view returns(uint256)
    {
        uint256 _eggs=calculateEggSell(getMyEggs());
        uint256 _eggsForShrimps=_eggs;
        if(hasDoubler[adr])
        {
            _eggsForShrimps=SafeMath.mul(_eggsForShrimps,2);
        }
        if(GoldOwner==adr)
        {
            _eggsForShrimps=SafeMath.mul(_eggsForShrimps,4);
        }
        return _eggsForShrimps;
    }
}

