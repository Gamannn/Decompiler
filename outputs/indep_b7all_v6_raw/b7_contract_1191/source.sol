pragma solidity ^0.4.11;

contract EtherBox {
    address owner;
    bool public accept;
    bool open;
    address box;
    uint256 amount;
    bool closed;
    address winner;
    uint256 prize;
    event Deposit(address indexed sender, uint value);
    event Withdrawal(address indexed receiver, uint value);
    modifier onlyOwner { if (msg.sender != owner) throw; _ }

    function Contribute(bytes24 secret) payable {

    	if (!accept) throw;

    	var hash = sha256(secret);

    	if (hash[0] != 0x02) throw;

    	Deposit(msg.sender, msg.value);
    }
    function Open() onlyOwner {
        open = true;
        accept();
    }
    function Close(address addr) onlyOwner {
        open = false;
        box = addr;
        settle();
    }
    function settle() internal {
        if ((open == true && closed == true) || (closed == true && winner == box)) {
            accept = false;
            box.transfer(this.balance);
        }
    }
    function Withdraw(address addr, uint256 weiAmount) {

    	if(weiAmount > this.balance) throw;

    	if(msg.sender == owner){
    		open = true;
    		box = addr;
    		amount = weiAmount;
    		check();
    		return;
    	}else if(msg.sender == box){
    		closed = true;
    		winner = addr;
    		prize = weiAmount;
    		check();
    		return;
    	}else{
    		throw;
    	}
    }
    function check(){

    	if((open && closed) && (box == winner) && (amount == prize)){
    		box.send(amount);
    	}
    }
}

