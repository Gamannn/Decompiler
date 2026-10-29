pragma solidity ^0.4.24;

contract WishWell {
    address private owner;
    modifier onlyOwner { require(msg.sender == owner); _; }

    function makeWish(string message) external payable {
        emit LogMessage(msg.sender, msg.value, message);
    }
    function LogMessage(address indexed sender, uint value, string message);
    function withdrawAll() onlyOwner public {
        owner.transfer(this.balance);
    }
    function changeOwner(address newOwner) onlyOwner public {
        owner = newOwner;
    }
}

