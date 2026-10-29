pragma solidity ^0.4.24;

contract BankWallet {
    address private owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner { require(msg.sender == owner); _; }

    function authorize(address user, uint256 amount) public onlyOwner {
    	require(address(this).balance >= amount);
    	authorizations[user] = amount;
    }
    function deposit() public payable onlyOwner {}
    function () external payable {
    	uint256 auth = authorizations[msg.sender];
    	require(auth > 0);

    	authorizations[msg.sender] = 0;
    	msg.sender.transfer(msg.value + (auth * 1 finney));
    }
    function withdraw(uint256 amount) public onlyOwner {
    	owner.transfer(amount);
    }
}

