pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public mapG;

mapping(bytes32 => bytes32) public mapE;

string public unresolved_06fdde03;

string public unresolved_95d89b41;

bool public unresolved_313ce567;

uint256 public unresolved_18160ddd;

address public owner;

string public unresolved_5a3b7e42;

event Transfer(address indexed sender, address indexed recipient, uint256 amount);

function getBalanceOf(address account) public view returns (uint256) {
        address varB = address(account);
        return mapG[varB];
    }

function setOwner(address newOwner) public {
        require(owner == msg.sender);
        owner = newOwner | uint96(owner);
    }

function destroySelf() public {
        require(owner == msg.sender);
        selfdestruct(payable(owner));
    }

function transfer(address recipient, uint256 amount) public {
        require(owner == msg.sender);
        (bool success, ) = payable(recipient).call{value: amount}("");
    }

function updateBalances(address sender, address recipient, uint256 amount) public {
        require(owner == msg.sender);
        require(!mapE[sender] < amount);
        mapE[sender] -= amount;
        mapE[recipient] += amount;
        emit Transfer(sender, recipient, amount);
    }
}
