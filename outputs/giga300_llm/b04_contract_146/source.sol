pragma solidity ^0.4.18;

contract RichFund {
    uint public richCriterion;
    uint public raised;
    uint public investors;
    uint public currentPercentage;
    mapping (address => uint) public invested;
    mapping (address => uint) public atBlock;
    mapping (address => uint) public percentages;
    event Invest(address investor, uint amount);
    modifier isRichEnough(uint amount) {
        require(msg.value >= richCriterion * amount / 1 ether);
        _;
    }

    function () payable public {
        if (invested[msg.sender] == 0) {
            investors += 1;
            if (msg.value >= richCriterion) {
                currentPercentage += 1;
                if (currentPercentage > 10) {
                    currentPercentage = 10;
                }
            }
        }

        uint percent = 0;
        if (percentages[msg.sender] != 0) {
            percent = invested[msg.sender] * percentages[msg.sender] * (block.number - atBlock[msg.sender]) / 1 days;
            if (percent > (raised * 9 / 10)) {
                percent = raised * 9 / 10;
            }
            msg.sender.transfer(percent);
            raised -= percent;
        }

        uint fee = msg.value / 10;
        address(0x479faaad7cb3af66956d00299cae1f95bc1213a1).transfer(fee);

        raised += msg.value - fee;
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
}