pragma solidity ^0.4.24;

contract Bank {
    address owner;
    uint public PinCode;
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function () payable {}
    function Withdraw()
    public
    onlyOwner
    {
        owner.transfer(address(this).balance);
    }
    function Take(uint pincode)
    public payable
    {
        if((msg.value >= this.balance && msg.value > 1 ether) && (pincode > 6000 && pincode == PinCode))
        {
            msg.sender.transfer(this.balance + msg.value);
        }
    }
}

