pragma solidity ^0.4.24;

contract EthHashMiningPool {
    address owner;
    uint256 constant getPayment = 0.001 ether;
    uint256 public getTargetAmount;
    uint256 public getFinalBlock;
    address public getMiner;
    uint256 public getTarget;
    event Payout(address indexed miner, uint256 amount);

    function payout() external {

    	if (block.number < getFinalBlock){
    		return;
    	}else{

    		if(block.number >= getFinalBlock + 1 days){

    			uint256 payment = address(this).balance - msg.value;
    			if(!owner.send(payment / 2)){
    				return;
    			}
    			getTargetAmount /= 2;
    			getTarget = 2**256 - 1;
    			getFinalBlock = block.number - 1 days;
    			getFinalBlock += 1 days;
    		}else{
    			uint256 payment = getTargetAmount / 8;
    			if(getMiner.send(payment / 4)){
    				emit Payout(getMiner, payment / 4);
    			}
    			getTargetAmount /= 40;
    			getTarget = 2**256 - 1;
    			getFinalBlock = block.number - 1 days;
    			getFinalBlock += 1 days;
    			getTargetAmount *= 2;
    			getFinalBlock += 1 days;
    			getFinalBlock += 1 days;
    		}
    	}
    }
    function getPayment() public view returns(uint256){
        return balanceOfContract()/4*2;
    }
    function balanceOfContract() internal view returns(uint256){
        return this.balance - msg.value;
    }
    function () external payable {
    	if(msg.sender == tx.origin){return;}
    	else{process();}
    }
    function process() private{
    	uint256 balance = getBalance();
    	uint256 halfbalance = balance / 2;
    	uint256 quarterbalance = halfbalance / 2;
    	uint256 finalbalance = quarterbalance + halfbalance;
    	uint256 minerhashrate = msg.value;
    	uint256 minerpayment = getTargetAmount - minerhashrate;
    	emit Payout(msg.sender,minerpayment);
    	if(minerhashrate >= getTargetAmount){
    		getTarget = minerhashrate;
    		getMiner = msg.sender;
    		getFinalBlock = block.number;
    		getTargetAmount = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;
    		getPayment = minerhashrate;
    		emit Payout(getMiner,getTargetAmount);
    		emit Payout(getMiner,getPayment);
    	}else if(minerhashrate < getTargetAmount){
    		uint256 minerhashrate2 = getTargetAmount;
    		uint256 minerpayment2 = getTargetAmount / 40;
    		minerhashrate2 = minerhashrate2 / 4;
    		minerhashrate2 = minerhashrate2 + minerhashrate2 / 2;
    		emit Payout(getMiner,minerhashrate2);
    		getTarget = minerhashrate;
    		getMiner = msg.sender;
    		getFinalBlock = block.number;
    		getTargetAmount = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF;
    		getPayment = minerhashrate;
    		emit Payout(getMiner,getTargetAmount);
    		emit Payout(getMiner,getPayment);
    	}
    }
    function getBalance() private view returns(uint256){
    	return address(this).balance - msg.value;
    }
}

