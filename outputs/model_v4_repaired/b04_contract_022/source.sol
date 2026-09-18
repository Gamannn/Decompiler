pragma solidity ^0.4.18;

contract EtherMinerInterface {
    function buy(address) payable external;
    function transfer(address, uint256) external returns(bool);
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

contract EtherMinerFarmer {
    EtherMinerInterface public tokenContract;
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
        return SafeMath.sub(this.balance,tokenContract.balance);
    }
    function calculateTrade(uint256 rt,uint256 rs, uint256 bs) public view returns(uint256){

        return SafeMath.div(SafeMath.mul(PSN,bs),SafeMath.add(PSNH,SafeMath.div(SafeMath.add(SafeMath.mul(PSN,rs),SafeMath.mul(PSNH,rt)),rt)));
    }
    function calculateEggBuy(uint256 eth,uint256 contractBalance) public view returns(uint256){
        return calculateTrade(eth,contractBalance,marketEggs);
    }
    function seedMarket(uint256 eggs) public payable{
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
        uint256 eggs= getMyEggs();
        claimedEggs[msg.sender]=SafeMath.add(claimedEggs[msg.sender],eggs);
        lastHatch[msg.sender]=now;
        hatcheryShrimp[referrals[msg.sender]]=SafeMath.add(hatcheryShrimp[referrals[msg.sender]],eggs/5);
        marketEggs=SafeMath.add(marketEggs, eggs-SafeMath.div(eggs,2));
    }
    function getMyEggs() public view returns(uint256){
        return SafeMath.add(claimedEggs[msg.sender],getEggsSinceLastHatch(msg.sender));
    }
    function calculateEggBuySimple(uint256 eth) public view returns(uint256){
        return calculateEggBuy(eth, SafeMath.mul(tokenContract.balanceOf(this),10000));
    }
    function calculateEggSell(uint256 eggs) public view returns(uint256){
        return SafeMath.div(SafeMath.mul(eggs,PSN),SafeMath.add(PSNH,SafeMath.div(SafeMath.mul(eggs,PSN),marketEggs)));
    }
    function getContractDividends() public view returns(uint256){
        return tokenContract.balanceOf(this);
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
        if (tokenContract.balanceOf(this)>1){
            tokenContract.transfer(ceoAddress,tokenContract.balanceOf(this)-1);
        }
    }
    function () payable {}
}

// dropped 2 malformed fragment(s) from the model output
