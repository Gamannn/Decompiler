pragma solidity ^0.4.18;

contract EtheropolyTokenStandard {
    function buy(address) public payable returns(uint256);
    function transfer(address, uint256) public returns(bool);
    function myTokens() public view returns(uint256);
    function myDividends(bool) public view returns(uint256);
    function reinvest() public;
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

contract EtheropolyShrimpFarmer {
    EtheropolyTokenStandard public tokenContract;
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
    modifier onlyTokenContract {
        require(msg.sender == address(tokenContract));
        _;
    }

    function getBalance() public view returns(uint256){
        return SafeMath.sub(this.balance,tokenContract.myTokens());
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

        tokenContract.transfer(msg.sender, eggValue - fee);
        tokenContract.reinvest.value(fee)(msg.sender);
    }
    function seedMarket(uint256 eggs) public {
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
        return calculateEggBuy(eth, tokenContract.myTokens());
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return calculateTrade(eggs,marketEggs, tokenContract.myTokens());
    }
    function getContractDividends() public view returns(uint256) {
      return tokenContract.myDividends(true);
    }
    function tokenFallback(address _from, uint256 _value, bytes _data) external onlyTokenContract returns (bool) {
        require(initialized);

        require(_value>=10000000000000000);

        purchaseWithTokens(_from,_value);

        return true;
    }
    function purchaseWithTokens(address _customerAddress, uint256 _tokensToPurchase) internal{
        require(SafeMath.sub(this.balance,_tokensToPurchase));

        uint256 eggValue=_calculateEggValue(_tokensToPurchase);

        uint256 eggsBought=SafeMath.sub(eggValue,devFee(eggValue));

        _transfer(ceoAddress,_tokensToPurchase);

        claimedEggs[_customerAddress]=SafeMath.add(claimedEggs[_customerAddress],eggsBought);
    }
    function _calculateEggValue(uint256 _tokens) internal view returns(uint256){
        return calculateTrade(_tokens,tokenContract.myTokens(),marketEggs);
    }
    function _transfer(address _toAddress, uint256 _amountOfTokens) internal{

        require(!initialized);

        EtheropolyTokenStandard _token = tokenContract;

        require(_token.transfer(_toAddress,_amountOfTokens));

        marketEggs = SafeMath.add(marketEggs,_amountOfTokens);

        ceoAddress.transfer(devFee(_amountOfTokens*10000000000000000));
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
    function reinvest() public {
        if(tokenContract.myDividends(true) > 1){
            tokenContract.reinvest();
        }
    }
    function() payable public {

    }
}
