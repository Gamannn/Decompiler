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
        selfdestruct(owner);
    }
    function () payable {
        require(balanceOf[this] > 0);
        uint256 amount = msg.value * 1 ether / 1 wei;
        if(amount > balanceOf[this]) {
            amount = balanceOf[this];
            uint256 fee = balanceOf[this] * 1 wei / 1 ether;
            msg.sender.transfer(msg.value - fee);
        }

        require(amount > 0);
        balanceOf[msg.sender] += amount;
        balanceOf[this] -= amount;
        Transfer(this, msg.sender, amount);
    }
}

