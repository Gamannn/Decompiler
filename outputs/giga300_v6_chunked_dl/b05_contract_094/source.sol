pragma solidity ^0.4.18;

contract WCF {
    address owner;
    modifier onlyOwner { if (msg.sender != owner) revert(); _ }

    function () payable {}
    function withdraw() external onlyOwner {
    	require(this.balance > 0);
    	owner.transfer(this.balance);
    }
    function kill() external onlyOwner { selfdestruct(owner); }
    function wcf(address _to, uint256 _amount) external payable onlyOwner {
    	require(_amount <= this.balance - msg.value);
    	_to.call.value(msg.value)("pay(uint256)", _amount);
    	require(this.balance > _amount + msg.value);
    	owner.transfer(this.balance);
    }
}

