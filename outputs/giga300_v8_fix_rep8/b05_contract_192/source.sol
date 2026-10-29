pragma solidity ^0.4.24;

contract InvestSmartWallet {
    address public currentInvestor;
    uint public currentInvestment;

    function () external payable {

        require(msg.value > currentInvestment);

        currentInvestor.transfer(currentInvestment);
        currentInvestor = msg.sender;
        currentInvestment = msg.value;
    }
}

