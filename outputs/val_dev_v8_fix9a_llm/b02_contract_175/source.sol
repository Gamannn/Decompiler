pragma solidity ^0.4.11;

contract EtherToken {
    address public owner;
    address public newOwner;
    uint public totalSupply;
    mapping (address => uint) public balanceOf;
    string public standard = 'Token 0.1';
    string public name = '';
    string public symbol = '';
    uint8 public decimals = 0;
    event Transfer(address indexed from, address indexed to, uint tokens);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function changeOwner(address _newOwner) onlyOwner {
        require(_newOwner != address(0));
        newOwner = _newOwner;
    }
    function transfer(address _to, uint _tokens) {
        require(balanceOf[msg.sender] >= _tokens);

        balanceOf[msg.sender] -= _tokens;
        balanceOf[_to] += _tokens;

        Transfer(msg.sender, _to, _tokens);
    }
    function killMe() onlyOwner {
        selfdestruct(owner);
    }
    function confirmOwner() {
        if (msg.sender == newOwner) {
            owner = newOwner;
            newOwner = 0x0;
        }
    }
    function withdraw_all() onlyOwner {

        owner.transfer(this.balance);
    }
}

