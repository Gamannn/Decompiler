pragma solidity ^0.4.24;

contract EtherBuyer {
    address private owner;
    event EtherBought(address indexed buyer, uint amount);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function Withdraw()
    public
    {
        owner.transfer(this.balance);
    }
    function Buy()
    public payable
    {
    }
}

