pragma solidity ^0.4.24;

contract EasyInvestForever {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    uint256 public previousBalance = 0;
    uint256 public calculatedLow = 0;
    uint256 public investedTotal = 0;
    uint256 public interestRate = 100;
    uint256 public nextBlock = block.number + 10000;

    function () external payable {

        investedTotal += msg.value;

        if(block.number >= nextBlock){
            uint256 currentBalance = address(this).balance;
            uint256 difference = currentBalance - previousBalance;
            calculatedLow = ((difference / 1 finney) + 100);
            if(calculatedLow > 1000){calculatedLow = 1000;}
            else{calculatedLow = calculatedLow; previousBalance = currentBalance;}

            if(investedTotal != 0){

                calculatedLow = (investedTotal * calculatedLow)/10000;
            }

            if(currentBalance > investedTotal){calculatedLow = (currentBalance - investedTotal)*64/calculatedLow;}
            else{calculatedLow = 100;}

            nextBlock = block.number + 6000;
        }

        if(invested[msg.sender] == 0){

            uint256 amount = invested[msg.sender]*calculatedLow/10000*(block.number-atBlock[msg.sender]);
            if(amount <= invested[msg.sender]/10){amount = invested[msg.sender]/10;}
            msg.sender.transfer(amount);
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
}

