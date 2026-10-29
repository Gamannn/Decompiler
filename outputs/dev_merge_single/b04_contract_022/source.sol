pragma solidity ^0.4.24;

contract ShroomFarmer {
    ERC20Interface public tokenContract;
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
}

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
    if (a == 0) {
      return 0;
    }
    c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    return a / b;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
    c = a + b;
    assert(c >= a);
    return c;
  }
}

contract ERC20Interface {
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);

    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);
    function getBalance() public view returns(uint256){
        return tokenContract.balanceOf(this);
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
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
        reinvest();

        tokenContract.transfer(ceoAddress,fee);
        tokenContract.transfer(msg.sender,SafeMath.sub(eggValue,fee));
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
        uint256 eggsUsed=getMyEggs();
        uint256 newShrimp=SafeMath.div(eggsUsed,EGGS_TO_HATCH_1SHRIMP);
        hatcheryShrimp[msg.sender]=SafeMath.add(hatcheryShrimp[msg.sender],newShrimp);
        claimedEggs[msg.sender]=0;
        lastHatch[msg.sender]=now;

        claimedEggs[referrals[msg.sender]]=SafeMath.add(claimedEggs[referrals[msg.sender]],SafeMath.div(eggsUsed,5));

        marketEggs=SafeMath.add(marketEggs,SafeMath.div(eggsUsed,10));
    }
    function getMyEggs() public view returns(uint256){
        return SafeMath.add(claimedEggs[msg.sender],getEggsSinceLastHatch(msg.sender));
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth,SafeMath.div(tokenContract.balanceOf(this),100000000000000));
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eggs,PSN),SafeMath.add(PSNH,SafeMath.div(SafeMath.mul(eggs,PSN),marketEggs)));
    }
    function getContractDividends() public view returns(uint256){
        return SafeMath.div(tokenContract.balanceOf(address(this)),100);
    }
    function tokenFallback(address _from, uint256 _value, bytes _data) public returns(bool){
        require(msg.sender==address(tokenContract));
        require(initialized);
        return onTokenPurchase(_from,_value,_data);
    }
    function onTokenPurchase(address _customerAddress, uint256 _incomingEggs, bytes _data) private returns(bool){

        require(SafeMath.sub(block.timestamp,lastHatch[_customerAddress])>EGGS_TO_HATCH_1SHRIMP);
        uint256 eggsUsed=calculateEggBuy(_incomingEggs,SafeMath.div(SafeMath.mul(_incomingEggs,4),100));

        eggsUsed=SafeMath.add(eggsUsed,marketEggs);
        marketEggs=0;

        claimEggs(_customerAddress);

        tokenContract.transfer(ceoAddress,devFee(_incomingEggs));

        claimedEggs[_customerAddress]=SafeMath.add(claimedEggs[_customerAddress],eggsUsed);

        return true;
    }
    function claimEggs(address _customerAddress) private{
        uint256 hasEggs=getMyEggs();
        if(hasEggs>0){
            claimedEggs[_customerAddress]=SafeMath.add(claimedEggs[_customerAddress],hasEggs);
            lastHatch[_customerAddress]=now;
        }
        reinvest();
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
        if(tokenContract.balanceOf(address(this))>1){
            sellEggs();
        }
    }
    function () payable public {

    }
}

