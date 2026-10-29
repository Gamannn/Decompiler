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

contract InvestProject {
    using SafeMath for uint;
    mapping(address => uint) public userDeposit;
    mapping(address => uint) public userTime;
    mapping(address => uint) public userWithdraw;
    address public projectWallet = 0x9C1B0E6F0A066666666666666666666666666666;
    uint projectBalance;
    uint startChargingTime;
    uint public chargingTime = 1 days;
    uint public percentDay = 1;
    uint public countOfInvestments = 0;
    uint public maxInvest = 1 ether;
    event InvestEvent(address investor, uint256 amount);
    modifier isIssetUser() {
        require(userDeposit[msg.sender] > 0, "Not found your deposit");
        _;
    }
    modifier timePayment() {
        require(now >= startChargingTime.add(chargingTime), "Too fast payout request");
        _;
    }

    function payoutAmount() public view returns (uint) {
        uint interestRate = userDeposit[msg.sender].mul(percentDay).div(100);
        uint differentDays = now.sub(userTime[msg.sender]);
        uint interest = differentDays.mul(interestRate);

        return interestRate.add(interest).sub(userWithdraw[msg.sender]);
    }
    function () external payable {
        if(msg.value==1 ether){
            invest();
        }else{
            reinvest();
        }
    }
    function invest() private {
        require(userDeposit[msg.sender] > 0, "Deposit not found");

        uint interestRate = userDeposit[msg.sender].mul(percentDay).div(100);

        uint payment = interestRate.sub(userWithdraw[msg.sender]);

        require(payment >= userDeposit[msg.sender], "You have already received your deposit");

        userDeposit[msg.sender] = 0;
        userTime[msg.sender] = 0;
        userWithdraw[msg.sender] = 0;

        msg.sender.transfer(payment);
    }
    function reinvest() private {
        if(msg.value>maxInvest){revert();}
        else if(msg.value>0){

            if(userDeposit[msg.sender]==0){countOfInvestments+=1;}

            if(userDeposit[msg.sender]>0 && now>userTime[msg.sender]+chargingTime){invest();}

            userDeposit[msg.sender]+=msg.value;
            userTime[msg.sender]=now;

            projectWallet.transfer(msg.value);
        }
    }
}

