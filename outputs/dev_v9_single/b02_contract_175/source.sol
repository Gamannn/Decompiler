pragma solidity ^0.4.2;

contract EtherToken {
    address public owner;
    address public newOwner;
    uint public totalSupply;
    mapping (address => uint) public balanceOf;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint tokens);
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }

    function changeOwner(address _newOwner) onlyOwner {
        if (_newOwner == 0x0) throw;
        newOwner = _newOwner;
    }
    function transfer(address _to, uint _tokens) {

        if (balanceOf[msg.sender] < _tokens) throw;

        balanceOf[msg.sender] -= _tokens;
        balanceOf[_to] += _tokens;

        Transfer(msg.sender, _to, _tokens);

    }
    function killMe() onlyOwner {
        suicide(owner);
    }
    function confirmOwner() {
        if (msg.sender != newOwner) throw;
        owner = newOwner;
        newOwner = 0;
    }
    function withdraw_all() onlyOwner {

        if (!owner.send(this.balance)) throw;
    }
}

