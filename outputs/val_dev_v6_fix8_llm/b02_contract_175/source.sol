pragma solidity ^0.4.11;

contract BitToken {
    address public owner;
    address public newOwner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'BitToken 0.1';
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

    function changeOwner(address _newOwner) {
      if (msg.sender != owner) throw;
      if (_newOwner == 0) throw;
      newOwner = _newOwner;
    }
    function transfer(address _to, uint256 _value) {

        if (balanceOf[msg.sender] < _value) throw;

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);

    }
    function killMe(){
    	if (msg.sender != owner) throw;
    	selfdestruct(owner);
    }
    function confirmOwner() {
    	if (msg.sender != newOwner) throw;
    	owner = newOwner;
    	delete newOwner;
    }
    function withdraw_all() {
    	if (msg.sender != owner) throw;
    	owner.send(this.balance);
    }
}

