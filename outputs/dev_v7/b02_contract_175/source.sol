pragma solidity ^0.4.13;

contract BITCOIN {
    address public owner;
    address public newOwner;
    uint public totalSupply;
    mapping (address => uint) public balanceOf;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    event Transfer(address indexed from, address indexed to, uint value);
    modifier only_owner()
    {
        if (msg.sender != owner) throw;
        _;
    }

    function changeOwner(address _owner)
    only_owner
    {
        if (_owner == 0) throw;
        newOwner = _owner;
    }
    function transfer(address _to, uint _value)
    {
        if (balanceOf[msg.sender] < _value) throw;
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe()
    only_owner
    {
        suicide(owner);
    }
    function confirmOwner()
    {
        if ( msg.sender != newOwner ) throw;
        owner = newOwner;
        delete newOwner;
    }
    function withdraw_all()
    only_owner
    {
        if(!owner.send(this.balance)) throw;
    }
}

