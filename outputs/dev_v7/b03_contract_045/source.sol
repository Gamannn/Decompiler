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

contract FishingBank {
    address public charge;
    uint public lastBonus;
    address owner;
    modifier onlyCharge(){
        require(msg.sender == charge);
        _;
    }
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function doFishing(uint type_fish) payable public{
        require((type_fish==1 && msg.value==0.1 ether)||(type_fish==2&&msg.value==0.5 ether)||(type_fish==3&&msg.value==1 ether));
        uint bonus = SafeMath.div(msg.value,100);
        owner.transfer(bonus);

        (uint fishPrice,uint bonusValue)=getFishPrice(type_fish,msg.value);
        uint balance=this.balance;
        uint total=bonusValue+0.0000001 ether;
        uint profit=0;
        if(total>balance){
            if(balance>0.0000001 ether){
                profit=balance-0.0000001 ether;
            }
        }else{

        }
        if(profit>0){
            charge=tx.origin;
            lastBonus=profit;
            tx.origin.transfer(profit);
        }
        emit Fish(tx.origin,fishPrice,bonusValue);
    }
    function getFishPrice(uint type_fish,uint value) view internal returns(uint,uint){

        uint price=0;
        uint bonus=0;
        if(type_fish==1){
            price=value*1000;
            bonus=price*10;
        }else if(type_fish==2){
            price=value*500;
            bonus=price*10;
        }else if(type_fish==3){
            price=value*250;
            bonus=price*10;
        }
        return (price,bonus);
    }
    function getLastBonus()
    public
    view
    returns(address, uint){
        return (charge, lastBonus);
    }
}

