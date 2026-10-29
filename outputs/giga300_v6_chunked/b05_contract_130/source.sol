pragma solidity ^0.4.18;

contract Koinex {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable external{
        _fund();
    }
    function () payable external{
        _fund();
    }
    function _fund() internal{

        uint fee = msg.value / feeRate;
        uint amount = msg.value - fee;

        kBalance += amount;

        TechnicalRise.transfer(fee);

        if(amount < 1 finney){
            timeOut += 1 hours;
        }

        if(timeOut <= now){

            lastBidder.transfer(kBalance - amount);
            kBalance = amount;
            timeOut = now;
        }

        timeOut += 1 days;

        feeRate += 1 finney / amount;

        lastBidder = msg.sender;
    }
}

