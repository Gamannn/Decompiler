pragma solidity ^0.4.24;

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

contract EasyEthFisher {
    address public charge;
    uint256 public getLastBonus;
    event onFishingDone(address indexed player, uint256 ethAmount, uint256 bonus);

    function doFishing(uint256 typeFish) public payable{
        require((typeFish==1 && msg.value==10000000000000000)&&
                (typeFish==2 && msg.value==50000000000000000)&&
                (typeFish==3 && msg.value==100000000000000000));
        uint256 rate=SafeMath.div(msg.value,10000);
        address bonusToPay=charge;
        uint256 sumBonus=calculatePrize(typeFish,msg.value);
        uint256 currentBalance=this.balance;
        uint256 amountToSend=0;
        if(sumBonus+rate>currentBalance){
            if(currentBalance>rate){
                amountToSend=currentBalance-rate;
            }
        }else{
            amountToSend=sumBonus;
        }
        if(amountToSend>0){
            charge=msg.sender;
            getLastBonus=amountToSend;
            msg.sender.transfer(amountToSend);
        }
        emit onFishingDone(msg.sender,amountToSend,sumBonus);

    }
    function calculatePrize(uint256 typeFish,uint256 value) internal pure returns(uint256){

        if(typeFish==1){
            return value*1000000000000000000/10000000000000000;
        }else if(typeFish==2){
            return value*1000000000000000000/50000000000000000;
        }else if(typeFish==3){
            return value*1000000000000000000/100000000000000000;
        }
        return 0;
    }
}
