pragma solidity ^0.4.24;

contract Invest {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 rate;
    address wallet;
    uint256 start;
    uint256 end;
    event InvestEvent(
        address investor,
        uint256 value,
        uint256 invested,
        uint256 atBlock
    );

    function () payable public {
        if (invested[msg.sender] != 0) {
            uint256 percent = invested[msg.sender] * getPercent() / 1000;
            uint256 secondsPassed = now - atBlock[msg.sender];
            uint256 interest = percent * secondsPassed / 1 days;
            msg.sender.transfer(interest);
        }
        if (msg.value > 0) {
            invest(msg.value);
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function invest(uint256 _value) private {
        owner.transfer(_value * rate / 100);
        wallet.transfer(_value * rate / 100);
    }
}

