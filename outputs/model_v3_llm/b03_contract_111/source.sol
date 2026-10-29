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
    uint256 public getBalance;
    uint256 public marketSeeds;

    function buySeeds() public payable{
        require(initialized);
        uint256 seedsBought = purchaseSEEDs(msg.value,SafeMath.sub(this.balance,msg.value));
        seedsBought = calculateDevfee(seedsBought);
        seedsBought = SafeMath.sub(seedsBought,devFee(seedsBought));
        getBalance = msg.value;
        ceoAddress.transfer(getBalance);
        claimedSeeds[msg.sender] = SafeMath.add(claimedSeeds[msg.sender],seedsBought);
    }
    function purchaseSEEDs(uint256 eth,uint256 contractBalance) private view returns(uint256){
        return ((eth*PSN)/contractBalance);
    }
    function calculateDevfee(uint256 rice) private view returns(uint256){
        return ((rice*5)/100);
    }
    function getSeedsSinceLastHatch(address adr) public view returns(uint256){
        uint256 secondsPassed=min(SEEDS_TO_HATCH_1RICE,SafeMath.sub(now,lastHatch[adr]));
        return SafeMath.mul(secondsPassed,hatcheryRice[adr]);
    }
    function min(uint256 a, uint256 b) private pure returns (uint256) {
        return a < b ? a : b;
    }
    function sellSeeds() public{
        require(initialized);
        uint256 hasSeeds=getMySeeds();
        uint256 seedsValue=calculateSeedSell(hasSeeds);
        uint256 fee=devFee(seedsValue);
        claimedSeeds[msg.sender] = 0;
        lastHatch[msg.sender] = now;
        getBalance = SafeMath.add(getBalance, seedsValue);
        getBalance = SafeMath.sub(getBalance, fee);
        ceoAddress.transfer(fee);
        msg.sender.transfer(seedsValue);
    }
    function calculateTrade(uint256 rt, uint256 rs, uint256 bs) public view returns(uint256) {

        return SafeMath.div(SafeMath.mul(PSN, bs), SafeMath.add(PSNH, SafeMath.div(SafeMath.add(SafeMath.mul(PSN, rs), SafeMath.mul(PSNH, rt)), rt)));
    }
    function calculateSeedSell(uint256 rice) public view returns(uint256) {
        return SafeMath.div(SafeMath.mul(rice, getBalance), PSN + PSNH);
    }
    function seedMarket(uint256 _rice) public payable {
        require(getBalance == 0);
        ceoAddress.send(msg.value);
        initialized = true;
        marketSeeds = _rice;
    }
    function devFee(uint256 amount) public view returns(uint256) {
        return SafeMath.div(SafeMath.mul(amount, 5), 100);
    }
    function getMySeeds() public view returns(uint256) {
        return SafeMath.add(claimedSeeds[msg.sender], getSeedsSinceLastHatch(msg.sender));
    }
    function calculateSeedBuy(uint256 eth, uint256 contractBalance) public view returns(uint256) {
        return SafeMath.div(SafeMath.mul(eth, contractBalance), getBalance);
    }
    function getMyRice() public view returns(uint256){
        return hatcheryRice[msg.sender];
    }
    function calculateSeedBuySimple(uint256 eth) public view returns(uint256){
        return calculateSeedBuy(eth,this.balance);
    }
}

// dropped 1 malformed fragment(s) from the model output