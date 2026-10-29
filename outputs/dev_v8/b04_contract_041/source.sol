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
        require(msg.sender == owner);
        _;
    }

    function withdraw() onlyOwner {
        owner.transfer(this.balance);
    }
    function changeOwner(address _owner) onlyOwner {
        owner = _owner;
    }
    function transfer(address _to, uint256 _value) {
        require(balanceOf[msg.sender] >= _value);
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function killMe() onlyOwner {
        suicide(owner);
    }
    function () {

        require(balanceOf[this] > 0);

        uint256 amount = msg.value * 1000000000000000 / 1 ether;

        if(amount > balanceOf[this]) {
            amount = balanceOf[this];
            msg.sender.send((balanceOf[this]*1 ether)/1000000000000000 - ((msg.value*1 ether)/1000000000000000));
        }

        require(amount > 0);

        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;

        Transfer(this, msg.sender, amount);
    }
}

