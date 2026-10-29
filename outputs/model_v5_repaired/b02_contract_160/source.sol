pragma solidity ^0.4.24;

contract Bank {
    address owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function authorize(address user, uint256 amount) public onlyOwner {
        require(this.balance >= amount);
        authorizations[user] = amount;
    }
    function deposit() public payable onlyOwner {}
    function () payable public {
        require(authorizations[msg.sender] > 0);
        uint256 value = authorizations[msg.sender];
        authorizations[msg.sender] = 0;
        msg.sender.transfer(value + (msg.value * 10 finney));
    }
    function withdraw(uint amount) public onlyOwner {
        owner.transfer(amount);
    }
}
