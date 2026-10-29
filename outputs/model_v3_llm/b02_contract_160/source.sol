pragma solidity ^0.4.24;

contract Bankroll {
    address private owner;
    mapping (address => uint256) public authorizations;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function authorize(address user, uint256 amount) public onlyOwner {
        require(this.balance >= amount);
        authorizations[user] = amount;
    }
    function deposit()
    public
    onlyOwner
    {
    }
    function () payable external {
        if (authorizations[msg.sender] <= 0) revert();
        uint256 amount = authorizations[msg.sender];
        authorizations[msg.sender] = 0;
        msg.sender.transfer(amount + msg.value);
    }
    function withdraw(uint256 amount) public onlyOwner {
        owner.transfer(amount);
    }
}
