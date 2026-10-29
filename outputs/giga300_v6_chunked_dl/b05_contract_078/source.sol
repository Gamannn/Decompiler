pragma solidity ^0.4.11;

contract BitToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'BitToken 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner{
        if(msg.sender != owner) throw;
        _;
    }

    function withdraw(){
        if(msg.sender != owner) throw;
        if(!owner.send(this.balance)) throw;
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

