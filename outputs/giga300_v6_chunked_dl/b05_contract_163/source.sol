pragma solidity ^0.4.24;

contract Bank {
    address owner;
    uint public PinCode;
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function ()
    public payable
    {

    }
}

