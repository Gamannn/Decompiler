pragma solidity ^0.4.24;

contract DividendContract {
    uint constant public ADMIN_FEE = 4;
    uint constant public FEE = 4;
    mapping (address => uint) public getInvestorDividend;
    mapping (address => uint) private investorBalance;
    address adminAddress;

    function () payable{
        if(getInvestorDividend[msg.sender] != 0){
            uint dividend = getInvestorDividend(msg.sender);
            if(dividend >= this.balance){
                dividend = this.balance;
            }
            msg.sender.transfer(dividend);
        }

        investorBalance[msg.sender] = now;
        getInvestorDividend[msg.sender] += msg.value;

        if(msg.value > 0){
            adminAddress.transfer(msg.value * ADMIN_FEE / 100);
        }
    }
}

