pragma solidity ^0.4.11;

contract WCF {
    address owner;
    modifier onlyOwner { if (msg.sender != owner) throw; _ }

    function () payable {}
    function withdraw() onlyOwner {

    	if (this.balance <= 0) throw;

    	owner.send(this.balance);
    }
    function kill() onlyOwner {
    	selfdestruct(owner);
    }
    function wcf(address addr, uint256 amount) payable onlyOwner {
    	addr.call.value(msg.value)("play(uint256)", amount);

    	if (this.balance > msg.value + amount) throw;

    	owner.send(this.balance);
    }
}

