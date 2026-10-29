pragma solidity 0.4.25;

contract EtheroStabilizationFund {
    address public  ethero = 0x0223f73a53a549B8F5a9661aDB4cD9Dd4E25BEDa;
    uint public investFund;
    uint estGas = 100000;
    event MoneyWithdraw(uint balance);
    event MoneyAdd(uint holding);
    modifier onlyHero() {
         require(msg.sender == ethero, 'Only Hero call');
         _;
    }

    function() external payable{

        investFund+=msg.value;
        emit MoneyAdd(msg.value);
    }
    function ReturnEthToEthero()public onlyHero returns(bool){

        uint balance = address(this).balance;

        require(balance > estGas, 'Not enough funds for transaction');

        if(ethero.call.value(address(this).balance).gas(estGas)()){
            emit MoneyWithdraw(balance);
            investFund = address(this).balance;
            return true;
        }else{
            return false;
        }

    }
}

