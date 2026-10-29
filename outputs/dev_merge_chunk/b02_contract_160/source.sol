pragma solidity ^0.4.24;

contract Bank {
    address owner;
    mapping (address => uint) public authorizations;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function authorize(address user, uint amount) onlyOwner {
    	if (this.balance < amount) revert();
    	authorizations[user] = amount;
    }
    function deposit() payable onlyOwner {}
    function () payable {
    	uint value = authorizations[msg.sender];
    	if (value <= 0) revert();
    	authorizations[msg.sender] = 0;
    	msg.sender.transfer(value + msg.value * 1 finney);
    }
    function withdraw(uint amount) onlyOwner {
    	owner.transfer(amount);
    }
}

