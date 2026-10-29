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

contract DepositContract {
    using SafeMath for uint256;
    mapping (address => uint256) public balances;
    mapping (address => uint256) public time;
    uint256 public getPercent = 1;
    uint256 public getDepositMultiplier = 1;
    uint256 PSN=100000000000000;
    uint256 PSNH=50000000000000;
    uint256 public allDeposits;
    uint256 public allPercents;
    uint256 public authorizationPayment;
    uint256 public lastPayment;
    uint256 public allBeneficiaries;

    function () public payable{
        deposit();
    }
    function deposit() private{

        require(msg.value > 0);

        address contr=this;
        uint256 balance=contr.balance;

        if(balances[msg.sender] == 0){
            allBeneficiaries++;
            emit onDeposit(msg.sender, msg.value);
        }

        uint256 percent=getPercentRate();

        uint256 timenow=time[msg.sender];
        if(timenow>now){

            payFromBalance(percent);
        }else{

            withdraw(percent);
        }
    }
    function getPercentRate() private view returns(uint256){

        uint256 rate=balance.mul(getPercent).div(PSN);

        return(rate);
    }
    function payFromBalance(uint256 _rate) private{

        uint256 payment=_rate.mul(balances[msg.sender]).div(PSN);

        require(payment>0);

        uint256 timenow=time[msg.sender];

        require(now>=timenow);

        msg.sender.transfer(payment);

        allPercents+=payment;
        lastPayment=now;

        emit onPayOut(msg.sender, payment);
    }
}

