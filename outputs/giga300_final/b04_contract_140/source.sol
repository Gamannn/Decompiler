pragma solidity ^0.4.24;

contract InvestMe {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address owner;
    uint256 rate;
    address wallet;
    uint256 start;
    event Invest(address investor, uint256 amount);

    function () payable public {
        if (invested[msg.sender] != 0) {
            uint256 eth = this.balance - atBlock[msg.sender];
            uint256 percent = eth * 100 / (block.timestamp - start); // Assuming start is a timestamp
            uint256 interest = invested[msg.sender] * percent / 1000;
            msg.sender.transfer(interest);
        }
        if (msg.value > 0) {
            invest(msg.sender, msg.value);
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
    }
    function invest(address _investor, uint256 _value) private {
        wallet.transfer(_value * rate / 100);
        _investor.transfer(_value * (start - rate) / 100);
    }
}
