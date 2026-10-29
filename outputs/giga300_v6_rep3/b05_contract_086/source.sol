pragma solidity ^0.4.18;

contract EtheroInvestment {
    address public ethero;
    uint public investFund;
    bool public ReturnEthToEthero = true;

    function () payable public{
        investFund += msg.value;
        emit Invest(msg.value);
    }
    function Invest(uint amount) internal returns(bool success){
        return true;
    }
}

