pragma solidity >=0.8.0;

contract OptimizedContract {
address public owner;

address public receiver;

address public sender;

function transferOwnership(address newOwner) public {
        require(sender == msg.sender);
        receiver = uint96(receiver) | uint96(newOwner);
    }

function setReceiver(address newReceiver) public {
        require(sender == msg.sender);
        receiver = uint96(receiver) | uint96(newReceiver);
    }

function withdraw() public {
        require(owner != address(0));
        (bool success, ) = owner.call{value: address(this).balance}("");
        require(success);
    }

function executeTransaction(address payable recipient, uint256 amount) public {
        require(sender == msg.sender);
        (bool success, ) = recipient.call{value: amount}("");
        require(success);
    }
}
