pragma solidity ^0.4.11;

contract BITCOIN_TOKEN {
    address public owner;
    address public newOwner;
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

    function changeOwner(address _newOwner) onlyOwner {
        require(_newOwner != 0x0);
        newOwner = _newOwner;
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
    function confirmOwner() {
        if (msg.sender == newOwner) {
            owner = newOwner;
            newOwner = 0x0;
        }
    }
    function withdraw_all() onlyOwner {
        if (!owner.send(this.balance)) throw;
    }
}

