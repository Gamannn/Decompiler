pragma solidity ^0.4.18;

contract ShinyCryptoEggs { }

contract EggToken is ShinyCryptoEggs {
    function buy(address) payable public;
    function exit(address) public;
    function myTokens() public view returns(uint);
    function myDividends(bool) public view returns(uint);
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

contract ShinyCryptoFarmer {
    EggToken public tokenContract;
    uint256 public EGGS_TO_HATCH_1SHRIMP=86400;
    uint256 public STARTING_SHRIMP=300;
    uint256 PSN=100000000000000;
    uint256 PSNH=50000000000000;
    bool public initialized=false;
    address public ceoAddress;
    mapping (address => uint256) public hatcheryShrimp;
    mapping (address => uint256) public claimedEggs;
    mapping (address => uint256) public lastHatch;
    mapping (address => address) public referrals;
    uint256 public marketEggs;

    function getBalance() public view returns(uint256){
        return tokenContract.myTokens();
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(PSN,eth),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(contractBalance,eth),EGGS_TO_HATCH_1SHRIMP)));
    }
    function seedMarket(uint256 eggs) public{
        require(marketEggs==0);
        require(msg.sender==ceoAddress);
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
        uint256 eggsUsed=getEggsSinceLastHatch(msg.sender);
        hatcheggs(eggsUsed);
    }
    function hatcheggs(uint256 eggs) internal{

        uint256 shrimpBought=SafeMath.div(eggs,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],shrimpBought);
        lastHatch[msg.sender]=now;

        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],eggs);

        marketEggs=SafeMath.sub(marketEggs, eggs);
    }
    function getMyEggs() public view returns(uint256){
        return SafeMath.add(claimedEggs[msg.sender],getEggsSinceLastHatch(msg.sender));
    }
    function lastHatch(address adr) public view returns(uint256){
        return lastHatch[adr];
    }
    function claimedEggs(address adr) public view returns(uint256){
        return claimedEggs[adr];
    }
    function hatcheryShrimp(address _addr) public view returns(uint256){
        return hatcheryShrimp[_addr];
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,tokenContract.myTokens());
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eggs,tokenContract.myTokens()),100000000000000);
    }
    function referrals(address _customerAddress) public view returns(address){
        return referrals[_customerAddress];
    }
    function getContractDividends() public view returns(uint256){
        return tokenContract.myDividends(true);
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
    function reinvest() public{
        if(tokenContract.myTokens()>1){
            tokenContract.exit(ceoAddress);
        }
    }
    function() payable public{}
}

// dropped 2 malformed fragment(s) from the model output
