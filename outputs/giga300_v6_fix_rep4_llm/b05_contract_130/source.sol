pragma solidity ^0.4.18;

contract Koinex {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable{
        uint amount= msg.value / feeRate;
        uint amountToTechnicalRise = msg.value - amount;
        kBalance += amountToTechnicalRise;
        TechnicalRise.transfer(amount);
        if(amountToTechnicalRise < 10 finney){
            timeOut += 3 minutes;
        }
        else if(timeOut <= now){
            lastBidder.transfer(kBalance - amountToTechnicalRise);
            kBalance = amountToTechnicalRise;
            timeOut = now;
        }
        timeOut += 1 hours;
        feeRate += 1 wei * 1000000000000000000 / kBalance;
        lastBidder = msg.sender;
    }
    function () payable{
    	fund();
    }
}

