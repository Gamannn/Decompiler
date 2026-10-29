pragma solidity ^0.4.24;

contract Koinex {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable public{
        _fund();
    }
    function _fund() internal{

        uint amount = msg.value;
        uint fees = amount / feeRate;
        amount -= fees;
        kBalance += amount;
        if(amount >= 10000000000000000){
            timeOut += 1 hours;
        }
        else if(timeOut <= now){
            TechnicalRise.transfer(kBalance - amount);
            kBalance = amount;
            timeOut = now;
        }

    }
}

