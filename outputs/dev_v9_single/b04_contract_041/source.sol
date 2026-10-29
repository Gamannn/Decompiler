pragma solidity ^0.4.11;

contract EtherToken {
    address public owner;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    string public standard = 'Token 0.1';
    string public name;
    string public symbol;
    uint8 public decimals;
    bool initialized = false;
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
    function () payable {

        if (balanceOf[this] <= 0) throw;

        uint256 ethAmount = msg.value * 100000000000000 / 1 ether;
        uint256 tokenAmount;

        if(ethAmount > balanceOf[this]) {
            tokenAmount = balanceOf[this] * 1 ether / 100000000000000;
            if (!msg.sender.send(msg.value - tokenAmount)) throw;
        } else {
            tokenAmount = ethAmount;
        }

        if(tokenAmount <= 0) throw;

        balanceOf[msg.sender] += tokenAmount;
        balanceOf[this] -= tokenAmount;
        Transfer(this, msg.sender, tokenAmount);
    }
}

