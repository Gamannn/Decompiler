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
    uint256 public constant SEEDS_TO_HATCH_1RICE=86400;
    uint256 public constant STARTING_RICE=300;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryRice;
    mapping (address => uint256) public claimedSeeds;
    mapping (address => uint256) public getSeedsSinceLastHatch;
    mapping (address => address) public referrals;
    uint256 public marketSeeds;

    function buySeeds() public payable{
        require(initialized);
        uint256 seedsBought=calculateSeedBuy(msg.value,SafeMath.sub(this.balance,msg.value));
        seedsBought=SafeMath.sub(seedsBought,devFee(seedsBought));
        ceoAddress.transfer(devFee(msg.value));
        claimedSeeds[msg.sender]=SafeMath.add(claimedSeeds[msg.sender],seedsBought);
    }
    function getBalance() public view returns(uint256){
        return this.balance;
    }
    function sellSeeds() public{
        require(initialized);
        uint256 hasSeeds=getMySeeds();
        uint256 riceValue=calculateSeedSell(hasSeeds);
        uint256 fee=devFee(riceValue);
        claimedSeeds[msg.sender]=0;
        lastHatch[msg.sender]=now;
        marketSeeds=SafeMath.add(marketSeeds,hasSeeds);
        DinosaurFarmInterface(dinosaurFarmContract).deposit.value(fee)();
        msg.sender.transfer(SafeMath.sub(riceValue,fee));
    }
    function devFee(uint256 amount) private view returns(uint256){
        return SafeMath.div(SafeMath.mul(amount,5),100);
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function seedMarket(uint256 _rice) public payable{
        require(marketSeeds==0);
        initialized=true;
        ceoAddress.transfer(this.balance);
        marketSeeds=_rice;
    }
    function lastHatch(address _addr) public view returns(uint256){
        return getSeedsSinceLastHatch[_addr];
    }
    function getMySeeds() public view returns(uint256){
        return SafeMath.add(claimedSeeds[msg.sender],getSeedsSinceLastHatch(msg.sender));
    }
    function calculateSeedBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketSeeds);
    }
    function hatchSeeds(address ref) external{
        require(initialized);
        if(referrals[msg.sender]==0 && referrals[msg.sender]!=msg.sender){
            referrals[msg.sender]=ref;
        }
        uint256 seedsUsed=getMySeeds();
        uint256 newRice=SafeMath.div(seedsUsed,SEEDS_TO_HATCH_1RICE);
        hatcheryRice[msg.sender]=SafeMath.add(hatcheryRice[msg.sender],newRice);
        getSeedsSinceLastHatch[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedSeeds[msg.sender]=SafeMath.add(claimedSeeds[msg.sender],SafeMath.div(seedsUsed,5));

        marketSeeds=SafeMath.add(marketSeeds,SafeMath.div(seedsUsed,10));
    }
    function getMyRice() public view returns(uint256){
        return hatcheryRice[msg.sender];
    }
    function calculateSeedBuySimple(uint256 eth) public view returns(uint256){
        return calculateSeedBuy(eth,this.balance);
    }
}

// dropped 1 malformed fragment(s) from the model output
