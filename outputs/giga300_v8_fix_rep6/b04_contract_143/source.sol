pragma solidity ^0.4.11;

contract EtherBox {
    address owner;
    uint constant private boxPrice = 0.001 ether;
    uint constant private minBet = 0.01 ether;
    mapping(address => uint) pendingWithdrawals;
    event Bet(address indexed sender, uint amount);
    event Collect(address indexed sender, uint amount);
    modifier onlyOwner { if (msg.sender != owner) throw; _ }

    function () {
        throw;
    }
    function kill() onlyOwner {
        suicide(owner);
    }
    function checkContractBalance() constant returns (uint balance) {
        return this.balance;
    }
    function bet(uint firstNumber, uint secondNumber) payable {
    	if (tx.origin != msg.sender) throw;

    	if (!(firstNumber > 0 && firstNumber <= 6)) throw;
    	if (!(secondNumber > 0 && secondNumber <= 6)) throw;

    	if (msg.value < boxPrice) throw;

    	uint random = getRandom();
    	uint sum = (random % 6) + 1 + ((getPendingWithdrawal() % 6) + 1);

    	if (sum == firstNumber + secondNumber) {

    		uint payout = 0;

    		if (firstNumber == secondNumber) {
    			payout = msg.value * 30;

    			if (random % 6 == 0 || random % 6 == 5) {
    				payout *= 3;
    			} else if (random % 6 == 1 || random % 6 == 4) {
    				payout *= 4;
    			} else if (random % 6 == 2 || random % 6 == 3) {
    				payout *= 5;
    			}
    		} else {
    			switch(sum) {
    				case 7:
    					payout = msg.value * 5;
    					break;
    				case 8:
    				case 9:
    					payout = msg.value * 6;
    					break;
    				case 10:
    				case 11:
    					payout = msg.value * 8;
    					break;
    				case 12:
    				case 13:
    					payout = msg.value * 10;
    					break;
    				case 14:
    				case 15:
    					payout = msg.value * 20;
    					break;
    			}
    		}

    		Bet(msg.sender, firstNumber, secondNumber, random % 6 + 1, sum - 1, payout);
    		msg.sender.transfer(payout);
    	} else {
    		Bet(msg.sender, firstNumber, secondNumber, random % 6 + 1, sum - 1, 0);
    	}
    }
    function getRandom() private returns (uint) {
    	return uint(sha3(
    		block.difficulty,
    		block.timestamp,
    		tx.origin,
    		this.balance,
    		getPendingWithdrawal(),
    		balanceOf(this),
    		checkContractBalance()
    	));
    }
    function collect(uint amount) onlyOwner {

        if (amount >= this.balance) throw;

        if (!owner.send(amount)) throw;
    }
}

