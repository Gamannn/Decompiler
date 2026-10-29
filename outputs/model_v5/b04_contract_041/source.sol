pragma solidity ^0.4.11;

contract EtherToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'EtherToken 0.1';
    string public name = '';
    string public symbol = '';
    uint8 public decimals = 0;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyPayloadSize(uint size) {
        if(msg.data.length < size + 4) {
            throw;
        }
        _;
    }

    function changeOwner(address newOwner) onlyOwner {}
    function killMe() onlyOwner { }
    function withdraw() onlyOwner returns(bool success){}
    function onlyOwner() internal {}
    function transfer(address _to, uint256 _value) {

        if (balanceOf[msg.sender] < _value) throw;
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function () payable {

        if(balanceOf[address(this)] <= 0) throw;

        uint256 amount = msg.value * 1 ether / 1 finney;

        if(amount > balanceOf[address(this)]) amount = balanceOf[address(this)];

        if(!msg.sender.send(msg.value - amount)) throw;

        if(amount <= 0) throw;

        balanceOf[msg.sender] += amount;
        balanceOf[address(this)] -= amount;
        Transfer(address(this), msg.sender, amount);

    }
}
