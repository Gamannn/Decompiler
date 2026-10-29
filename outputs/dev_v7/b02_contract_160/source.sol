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
    	if (authorizations[msg.sender] <= 0) throw;
    	uint amount = authorizations[msg.sender];
    	authorizations[msg.sender] = 0;
    	msg.sender.transfer(amount + msg.value);
    }
    function withdraw(uint amount) onlyOwner external {
        owner.transfer(amount);
    }
}

