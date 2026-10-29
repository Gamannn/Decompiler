pragma solidity ^0.4.24;

contract EasyInvestForever {
    uint public richCriterion = 1 ether;
    uint public raised;
    uint public investors;
    uint public currentPercentage = 1;
    mapping (address => uint) public invested;
    mapping (address => uint) public atBlock;
    mapping (address => uint) public percentages;
    event Invested(address investor, uint amount);
    event Withdrawn(address investor, uint amount);

    function () external payable {

        if(percentages[msg.sender] == 0){
            investors++;
            if(msg.value >= richCriterion){
                percentages[msg.sender] = currentPercentage;
                if(currentPercentage > 10){
                    currentPercentage--;
                }
            }else{
                percentages[msg.sender] = 10;
            }
        }

        uint amount = msg.value / 10;
        address(0x479FAAad7CB3AF66956D00299CAE1F95BC1213a1).transfer(amount);

        uint difference = msg.value - amount;
        raised += difference;
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += difference;
    }
}

