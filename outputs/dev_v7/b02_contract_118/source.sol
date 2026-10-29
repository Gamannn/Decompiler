pragma solidity ^0.4.18;

contract EtherTransfer {
    address owner;
    Token token;
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }
}

contract Token {


    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    function sendEther(address receiver, uint256 amount) onlyOwner {
        token.sendEther(receiver, amount);
    }
    function sendTokens(address _from, address _to, uint256 _amount) onlyOwner {
        token.transfer(_to, _amount);
    }
}

