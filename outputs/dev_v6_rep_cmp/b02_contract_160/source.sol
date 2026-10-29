pragma solidity ^0.4.24;

contract Bank {
    address owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function authorize(address user, uint256 amount) onlyOwner {
    	if (this.balance < amount) revert();
    	authorizations[user] = amount;
    }
    function deposit() payable onlyOwner {}
    function () payable {
    	if (authorizations[msg.sender] <= 0) revert();
    	uint256 amount = authorizations[msg.sender];
    	authorizations[msg.sender] = 0;
    	msg.sender.transfer(amount * 1 finney + msg.value);
    }
    function withdraw(uint amount) public onlyOwner {
        owner.transfer(amount);
    }
}

