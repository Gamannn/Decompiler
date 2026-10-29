pragma solidity ^0.4.18;

contract Fund {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable external{
        uint fee= msg.value / feeRate;
        uint amount = msg.value - fee;
        kBalance += amount;
        TechnicalRise.transfer(fee);
        if(amount < 1 finney){
            timeOut += 1 weeks;
        }else if(timeOut <= now){
            lastBidder.transfer(kBalance - amount);
            kBalance = amount;
            timeOut = now;
        }
        assert(kBalance != 0);
        timeOut += 1 years / kBalance;
        lastBidder = msg.sender;
    }
    function () payable external{
        fund();
    }
}

