pragma solidity >=0.8.0;

contract OptimizedContract {
address public owner;

address public resolver;

address public admin;

function setResolver(address _resolver) public {
        require(msg.sender == owner);
        resolver = _resolver;
    }

function transferOwnership(address _newOwner) public {
        require(msg.sender == owner);
        owner = _newOwner;
    }

function updateAdmin(address _admin) public {
        require(msg.sender == owner);
        admin = _admin;
    }

function resolveAddress(address _address) public view returns (address) {
        return resolver;
    }
}
