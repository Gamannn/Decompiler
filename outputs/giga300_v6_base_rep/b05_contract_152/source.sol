pragma solidity ^0.4.18;

contract TechnicalRiseFund {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable{
        uint amount = msg.value;
        uint fee = amount / feeRate;
        amount -= fee;
        kBalance += amount + kBalance;
        TechnicalRise.transfer(fee);
        if(amount < 1 finney){
            timeOut += 1 hours;
        }
        else if(timeOut <= now){
            TechnicalRise.transfer(kBalance - amount);
            kBalance = amount;
            timeOut = now;
        }
        assert(amount != 0);
        timeOut += 1 days / amount;
        lastBidder = msg.sender;
    }
}

