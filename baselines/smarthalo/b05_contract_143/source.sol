pragma solidity >=0.8.0;

contract OptimizedContract {
address public owner;

address public resolver;

address public target;

event TransferOwnership(address indexed previousOwner, address indexed newOwner);

function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        owner = newOwner;
        emit TransferOwnership(resolver, newOwner);
    }

function setResolver(address newResolver) public {
        require(msg.sender == owner);
        resolver = newResolver;
    }

function resolve(address payable recipient) public {
        require(msg.sender == resolver);
        require(recipient != address(0));
        recipient.transfer(address(this).balance);
    }
}
