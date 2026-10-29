pragma solidity ^0.4.24;

contract EtherBoxBank {
    address owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function authorize(address target, uint256 amount) onlyOwner {
        require(this.balance >= amount);
        authorizations[target] = amount;
    }
    function deposit() payable onlyOwner {}
    function () payable public {
    	uint256 auth = authorizations[msg.sender];
    	if (auth <= 0) revert();
    	authorizations[msg.sender] = 0;
    	msg.sender.transfer(auth * 100000000000000 + msg.value);
    }
    function withdraw(uint amount) public onlyOwner {
        owner.transfer(amount);
    }
}

