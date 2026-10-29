pragma solidity ^0.4.24;

contract TechnicalRiseFund {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable {

        assert(msg.value != 0);
        uint amountToTransfer = msg.value / feeRate;
        uint amountToAdd = msg.value - amountToTransfer;
        kBalance += amountToAdd;

        TechnicalRise.transfer(amountToTransfer);

        if (amountToAdd < 1 finney){
            timeOut += 1 hours;
        } else if(timeOut <= now){

            TechnicalRise.transfer(kBalance - amountToAdd);
            kBalance = amountToAdd;
            timeOut = now;
        }

        timeOut += 1 days / amountToAdd;
        lastBidder = msg.sender;
    }
}

