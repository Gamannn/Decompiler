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

contract RiceFarm {
    uint256 public SEEDS_TO_HATCH_1RICE;
    uint256 public STARTING_RICE;
    uint256 PSN=10000;
    uint256 PSNH=5000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryRice;
    mapping (address => uint256) public claimedSeeds;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketSeeds;

    function buySeeds() public payable{
    require(initialized);
    uint256 seedsBought = purchaseSeeds(msg.value,SafeMath.sub(this.balance,msg.value));
    uint256 fee = devFee(seedsBought);
    devFeeWithdraw(fee);
    hatcheryRice[msg.sender] = SafeMath.add(hatcheryRice[msg.sender],seedsBought);
    }
    function purchaseSeeds(uint256 eth,uint256 contractBalance) private view returns(uint256){
    return SafeMath.div(SafeMath.mul(eth,contractBalance),this.balance);
    }
    function devFee(uint256 amount) private view returns(uint256){
    return SafeMath.div(SafeMath.mul(amount,5),100);
    }
    function devFeeWithdraw(uint256 amount) private{
    ceoAddress.transfer(amount);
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
    uint256 hasSeeds=safeSub(getMySeeds(),safeDiv(now-lastHatch[msg.sender],SEEDS_TO_HATCH_1RICE));
    uint256 seedsValue=calculateSeedSell(hasSeeds);
    uint256 fee=devFee(seedsValue);
    claimedSeeds[msg.sender]=0;
    lastHatch[msg.sender]=now;
    marketSeeds=SafeMath.safeAdd(marketSeeds,hasSeeds);
    ceoAddress.transfer(fee);
    msg.sender.transfer(SafeMath.safeSub(seedsValue,fee));
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(b <= a);
      return a - b;
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
      assert(b > 0);
      uint256 c = a / b;
      assert(a == b * c + a % b);
      return c;
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateSeedSell(uint256 rice) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(rice,PSN),SafeMath.add(PSNH,SafeMath.div(SafeMath.mul(rice,PSN),marketSeeds)));
    }
    function seedMarket(uint256rice) public payable{
    require(marketSeeds==0);
    initialized = true;
    ceoAddress = msg.sender;
    marketSeeds=rice;
    }
    function getMySeeds() public view returns(uint256){
        return SafeMath.add(claimedSeeds[msg.sender],getSeedsSinceLastHatch(msg.sender));
    }
    function calculateSeedBuy(uint256 eth,uint256 contractSEEDS) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eth,contractSEEDS),SafeMath.add(contractSEEDS,marketSeeds));
    }
    function getMyRice() public view returns(uint256){
        return hatcheryRice[msg.sender];
    }
    function calculateSeedBuySimple(uint256 eth) public view returns(uint256){
        return calculateSeedBuy(eth,this.balance);
    }
}

// dropped 1 malformed fragment(s) from the model output
