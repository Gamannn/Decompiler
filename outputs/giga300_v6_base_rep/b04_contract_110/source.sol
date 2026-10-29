pragma solidity ^0.4.11;

contract Payout {
    address miner;
    uint targetAmount;
    uint payment;
    uint finalBlock;
    address public getMiner;
    uint public getTarget;
    event PayoutEvent(address indexed _miner, uint _targetAmount, uint _payment);
    modifier onlyOwner { if (msg.sender == miner) _ }

    function payout() {

    	if (block.number < getTarget()) return;

    	uint amount = getBalance();

    	if (block.number >= getTarget() + 10000) {

    		miner.transfer(amount / 2);

    		payment /= 2;

    		targetAmount = 0;
    		finalBlock = block.number - 10000;
    		getTarget = block.number + 10000;

    		PayoutEvent(getMiner, getTargetAmount(), payment);
    		PayoutEvent(miner, getTargetAmount(), payment);
    		return;
    	}

    	uint minerShare = amount / 8;

    	getMiner.transfer(minerShare);

    	miner.transfer(amount / 2);

    	PayoutEvent(getMiner, getTargetAmount(), payment);
    	PayoutEvent(miner, getTargetAmount(), payment);

    	targetAmount = amount / 64;
    }
    function getBalance() constant returns(uint) {
    	return this.balance - msg.value;
    }
    function getTargetAmount() constant returns(uint) { return targetAmount; }
    function getPayment() constant returns(uint){
    	return balanceOf() / 4 * 3;
    }
    function balanceOf() internal constant returns(uint){
    	return this.balance - msg.value;
    }
    function getFinalBlock() constant returns(uint) { return payment; }
    function () payable external {

    	if(msg.sender != tx.origin) return;

    	check();

    	uint amount = getTargetAmount();
    	var total = this.balance / 4 + this.balance / 2;

    	PayoutEvent(msg.sender, amount, msg.value);

    	if(amount < targetAmount) {
    		targetAmount = amount;
    		getMiner = msg.sender;
    		payment = msg.value;
    		finalBlock = block.number - 10000;
    		if(finalBlock > block.number + 10000) finalBlock = block.number + 10000;
    		PayoutEvent(getMiner, targetAmount, payment);
    		PayoutEvent(targetAmount, payment);
    	}
    }
    function check() internal {
    	if(block.number >= getFinalBlock()) {
    		mining();
    	}
    }
    function mining() internal {
    	uint amount = getTargetAmount();
    	uint value = safeDiv(this.balance - msg.value, 4);
    	uint fee = safeDiv(value, 2);
    	address miner = getMiner;

    	if(!miner.send(fee)) throw;
    	if(!miner.send(value)) throw;

    	PayoutEvent(miner, amount, value);

    	targetAmount = amount;
    	getMiner = 0x0;
    	finalBlock = block.number - 10000;
    	if(finalBlock > block.number + 10000) finalBlock = block.number + 10000;
    	PayoutEvent(getMiner, targetAmount, payment);
    	PayoutEvent(targetAmount, payment);
    }
    function safeDiv(uint a, uint b) internal returns (uint) {
    	assert(b > 0);
    	uint c = a / b;
    	assert(a == b * c + a % b);
    	return c;
    }
}

