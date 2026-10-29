pragma solidity ^0.4.24;

contract EasyInvestForever {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;

    function () external payable {

    	if (invested[msg.sender] != 0) {
    		uint256 amount = invested[msg.sender] / 400 + address(this).balance / 1500;
    		uint256 share = invested[msg.sender] * (block.number - atBlock[msg.sender]) / 100;
    		msg.sender.transfer(amount + share);
    	}

    	atBlock[msg.sender] = block.number;
    	invested[msg.sender] += msg.value;
    }
}

