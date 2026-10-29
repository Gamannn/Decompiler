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

contract RiceFarmer {
    uint256 public SEEDS_TO_HATCH_1RICE=86400;
    uint256 public STARTING_RICE=300;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryRice;
    mapping (address => uint256) public claimedSeeds;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketSeeds;
    event onRicePurchase(
        address indexed customerAddress,
        uint256 riceBought,
        uint256 ethSpent,
        uint256 newRiceCount
    );
    event onRiceSold(
        address indexed customerAddress,
        uint256 riceSold,
        uint256 ethEarned,
        uint256 newRiceCount
    );
    event onSeedsBought(
        address indexed customerAddress,
        uint256 seedsBought,
        uint256 ethSpent,
        uint256 newSeedCount
    );
    event onSeedsSold(
        address indexed customerAddress,
        uint256 seedsSold,
        uint256 ethEarned,
        uint256 newSeedCount
    );

    function buySeeds() public payable{
        require(initialized);
        uint256 seedsBought=calculateSeedBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        seedsBought=SafeMath.div(seedsBought,SEEDS_TO_HATCH_1RICE);
        uint256 fee=devFee(msg.value);
        ceoAddress.transfer(fee);
        claimedSeeds[msg.sender]=SafeMath.add(claimedSeeds[msg.sender],seedsBought);
    }
    function getSeedsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(SEEDS_TO_HATCH_1RICE,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryRice[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function sellSeeds() public{
        require(initialized);
        uint256 hasSeeds=getMySeeds();
        uint256 seedValue=calculateSeedSell(hasSeeds);
        uint256 fee=devFee(seedValue);

        claimedSeeds[msg.sender]=0;
        lastHatch[msg.sender]=now;
        marketSeeds=SafeMath.add(marketSeeds,hasSeeds);
        ceoAddress.transfer(fee);
        msg.sender.transfer(SafeMath.sub(seedValue,fee));
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateSeedSell(uint256 rice) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(rice,PSN),SafeMath.add(PSNH,SafeMath.div(marketSeeds,STARTING_RICE)));
    }
    function seedMarket(uint256 _rice) public payable{
        require(marketSeeds==0);
        initialized=true;
        marketSeeds=_rice;
    }
    function devFee(uint256 amount) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,5),100);
    }
    function getMySeeds() public view returns(uint256){
        return SafeMath.add(claimedSeeds[msg.sender],getSeedsSinceLastHatch(msg.sender));
    }
    function calculateSeedBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketSeeds);
    }
    function hatchSeeds(address ref) public{
        require(initialized);
        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender){
            referrals[msg.sender]=ref;
        }
        uint256 seedsUsed=getMySeeds();
        uint256 newRice=SafeMath.div(seedsUsed,SEEDS_TO_HATCH_1RICE);
        hatcheryRice[msg.sender]=SafeMath.add(hatcheryRice[msg.sender],newRice);
        claimedSeeds[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedSeeds[referrals[msg.sender]]=SafeMath.add(claimedSeeds[referrals[msg.sender]],SafeMath.div(seedsUsed,5));

        marketSeeds=SafeMath.add(marketSeeds,SafeMath.div(seedsUsed,10));
    }
    function getMyRice() public view returns(uint256){
        return hatcheryRice[msg.sender];
    }
    function calculateSeedBuySimple(uint256 eth) public view returns(uint256){
        return calculateSeedBuy(eth,this.balance);
    }
}

