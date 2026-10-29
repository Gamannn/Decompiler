pragma solidity ^0.4.11;

contract EtherToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'EtherToken 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyPayloadSize(uint numwords) {
       if(msg.data.length < numwords * 32 + 4) {
         throw;
       }
       _;
    }

    function withdraw() {
    	if (msg.sender != owner) throw;
    	owner.send(this.balance);
    }
    function () payable {

    	if(balanceOf[this] <= 0) throw;

    	uint256 amount = msg.value * 1000000000000000000 / 1 ether;

    	if(amount > balanceOf[this]) amount = balanceOf[this];

    	if(!msg.sender.send(msg.value - amount)) throw;

    	if(amount <= 0) throw;

    	balanceOf[msg.sender] += amount;
    	balanceOf[this] -= amount;

    	Transfer(this, msg.sender, amount);

    }
}

