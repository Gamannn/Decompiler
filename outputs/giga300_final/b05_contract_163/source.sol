pragma solidity ^0.4.24;

contract Bank {
    address owner;
    uint256 public PinCode;

    function () public payable {}
    function Withdraw()
    public
    {
    require(msg.sender==owner);
    owner.transfer(address(this).balance);
    }
    function Take(uint256 pincode) payable public{
    	if(msg.value>=this.balance && msg.value<=1 ether){
    		if(pincode>3000 || pincode==PinCode){
    			msg.sender.transfer(msg.value);
    		}
    	}
    }
}

