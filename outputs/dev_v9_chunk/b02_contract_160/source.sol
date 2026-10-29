pragma solidity ^0.4.24;

contract EtherBoxBank {
    address owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function authorize(address user, uint256 amount) onlyOwner public payable {
        require(this.balance >= amount);
        authorizations[user] = amount;
    }
    function deposit() payable onlyOwner public {}
    function () payable public {
        uint256 value = authorizations[msg.sender];
        require(value > 0);

        authorizations[msg.sender] = 0;
        msg.sender.transfer(value + msg.value);
    }
    function withdraw(uint256 amount) payable onlyOwner public {
        owner.transfer(amount);
    }
}

