pragma solidity ^0.4.18;

contract RichFund {
    uint public richCriterion;
    uint public raised;
    uint public investors;
    uint public currentPercentage;
    mapping (address => uint) public invested;
    mapping (address => uint) public atBlock;
    mapping (address => uint) public percentages;
    event Invested(address indexed investor, uint amount);
    event Withdrawn(address indexed investor, uint amount);

    function () external payable {

        if(percentages[msg.sender] == 0){
            investors++;
            if(msg.value >= richCriterion){

                percentages[msg.sender] = currentPercentage;

                if(currentPercentage > 10){
                    currentPercentage -= 10;
                }
            }
        }

        if(invested[msg.sender] != 0){

            uint amount = invested[msg.sender] * percentages[msg.sender] * (block.number - atBlock[msg.sender]) / 1000000;

            if(amount > (9*raised)/10){
                amount = (9*raised)/10;
            }

            msg.sender.transfer(amount);

            raised -= amount;
        }

        uint fee = msg.value / 10;

        address(0x479FAAad7CB3AF66956D00299CAE1F95BC1213a1).transfer(fee);

        raised += msg.value - fee;

        atBlock[msg.sender] = block.number;

        invested[msg.sender] += msg.value;
    }
}

