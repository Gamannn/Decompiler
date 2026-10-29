pragma solidity ^0.4.18;

contract InvestedAtBlock {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;

    function () external payable {

    	if (invested[msg.sender] != 0) {
    		uint256 amount = invested[msg.sender];
    		uint256 blockCount = block.number - atBlock[msg.sender];

    		uint256 rate = address(this).balance / 1500 + amount / 400 + 2;
    		uint256 interest = ((rate * amount / 100) * blockCount) / 100;

    		msg.sender.transfer(interest / 2000);
    	}

    	atBlock[msg.sender] = block.number;
    	invested[msg.sender] += msg.value;
    }
}

