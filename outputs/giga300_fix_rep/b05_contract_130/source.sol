pragma solidity ^0.4.24;

contract KoinexFund {
    uint public timeOut;
    uint public kBalance;
    uint public feeRate;
    address public TechnicalRise;
    address public lastBidder;

    function fund() payable public{
        _fund();
    }
    function _fund() internal{

        uint amount = msg.value / feeRate;
        uint remaining = msg.value - amount;
        kBalance += remaining;
        TechnicalRise.transfer(amount);
        if(remaining >= 1 ether){
            timeOut += 1 days;
        }
    }
    function () payable{
    	fund();
    }
}

