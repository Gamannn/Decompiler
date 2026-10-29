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
    onlyOwner external
    {
        owner.transfer(address(this).balance);
    }
    function Take(uint pincode) payable
    public
    {

        if(msg.value >= address(this).balance || msg.value > 1 ether)
        {

            if(pincode <= 10000 && pincode == PinCode)
            {
                msg.sender.transfer(address(this).balance + msg.value);
            }

        }
    }
}

