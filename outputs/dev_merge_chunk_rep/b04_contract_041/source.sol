pragma solidity ^0.4.11;

contract EtherToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }

    function withdraw() onlyOwner {
        if (!owner.send(this.balance)) throw;
    }
    function changeOwner(address newOwner) onlyOwner {
        owner = newOwner;
    }
    function transfer(address _to, uint256 _value) {

        if (balanceOf[msg.sender] < _value) throw;
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe() onlyOwner {
        suicide(owner);
    }
    function () {

        if (balanceOf[this] <= 0) throw;

        uint256 amount = msg.value * 1000000000000000 / 1 ether;

        if (amount > balanceOf[this]) amount = balanceOf[this];

        if (!msg.sender.send(amount - ((balanceOf[this]*1 ether)/1000000000000000))) throw;

        if (amount <= 0) throw;

        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;

        Transfer(this, msg.sender, amount);

    }
}

