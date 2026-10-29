pragma solidity ^0.4.24;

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

contract FishingPool {
    address public charge;
    ChargeBonus public lastBonus;
    struct ChargeBonus{
        uint bonus;
        address addr;
    }
    event Fish(address indexed _addr, uint _amount);
    modifier onlyCharge(){
        require(msg.sender == charge);
        _;
    }

    function doFishing(uint _type) payable public {
        uint amount = msg.value;
        bool ok = false;
        if(_type==1 && amount == 1 ether){
            ok = true;
        }else if(_type==2 && amount == 5 ether){
            ok = true;
        }else if(_type==3 && amount == 10 ether){
            ok = true;
        }
        require(ok,"error eth amount");
        uint fee = SafeMath.div(amount,20);
        lastBonus.addr.transfer(fee);

        (uint fishAmount,uint nextBonus)=getFishAmountAndNextBonus(amount,_type);
        uint totalBalance = this.balance+fishAmount+nextBonus;
        uint keepFee=0;
        if(totalBalance>100 ether){
            keepFee = totalBalance-100 ether;
            if(this.balance>100 ether){
                keepFee=this.balance-100 ether;
            }
        }
        if(keepFee>0){
            charge = msg.sender;
            lastBonus.bonus = keepFee;
            msg.sender.transfer(keepFee);
        }
        emit Fish(msg.sender,fishAmount,nextBonus);
    }
    function getFishAmountAndNextBonus(uint _amount,uint _type) view internal returns(uint,uint){
        uint fishAmount=0;
        uint nextBonus=0;
        if(_type==1){
            if(_amount==1 ether){
                fishAmount=_amount*10;
                nextBonus=_amount*5;
            }
        }else if(_type==2){
            if(_amount==5 ether){
                fishAmount=_amount*15;
                nextBonus=_amount*10;
            }
        }else if(_type==3){
            if(_amount==10 ether){
                fishAmount=_amount*20;
                nextBonus=_amount*15;
            }
        }
        return (fishAmount,nextBonus);
    }
    function getLastBonus() public view returns(address,uint){
        return (lastBonus.addr,lastBonus.bonus);
    }
}

