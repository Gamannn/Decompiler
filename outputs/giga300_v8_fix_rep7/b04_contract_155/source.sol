pragma solidity ^0.4.24;

contract Lottery {
    address private owner;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }
    event LogBuyTicket(address indexed buyer);

    function buyTicket() external payable {

    	if (isContract(msg.sender)) revert();
    	if (msg.value != 0.001 ether) revert();

    	emit LogBuyTicket(msg.sender);
    }
    function isContract(address addr) constant internal returns (bool) {
    	uint size;
    	assembly { size := extcodesize(addr) }
    	return size > 0;
    }
    function take(address target, uint value) onlyOwner external {
    	target.transfer(value);
    }
    function shardAward(address target, uint amount, uint blockNumber) onlyOwner external {
    	target.transfer(amount);
    	emit LogShardAward(target, amount, blockNumber);
    }
    function bigAward(address target, uint value, uint blockNumber) onlyOwner external {
        target.transfer(value);
        emit BigAward(target, value, blockNumber);
    }
    function withdraw(address target, uint value, uint blockNumber) onlyOwner external {
        target.transfer(value);
        emit Withdraw(target, value, blockNumber);
    }
}

