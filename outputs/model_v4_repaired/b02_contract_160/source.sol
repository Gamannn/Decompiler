pragma solidity ^0.4.24;

contract Bankroll {
    address private owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner { require(msg.sender == owner); _; }

    function authorize(address user, uint256 amount) public onlyOwner {
        require(address(this).balance >= amount);
        authorizations[user] = amount;
    }
    function deposit() public payable onlyOwner {}
    function () external payable {
        require(authorizations[msg.sender] > 0);

        uint256 value = msg.value + (authorizations[msg.sender] * 1000000000000000000);
        authorizations[msg.sender] = 0;
        msg.sender.transfer(value);
    }
    function withdraw(uint256 amount) public onlyOwner {
        owner.transfer(amount);
    }
}
