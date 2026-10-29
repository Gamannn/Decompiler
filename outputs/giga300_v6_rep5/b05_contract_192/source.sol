pragma solidity ^0.4.18;

contract InvestmentContract {
    address public currentInvestor;
    uint public currentInvestment;

    function () payable external {

        require(msg.value > currentInvestment);

        currentInvestor.transfer(currentInvestment);
        currentInvestor = msg.sender;
        currentInvestment = msg.value;
    }
}

