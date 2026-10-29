pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public balance;

string public description;

uint256 public lastUpdated;

mapping(bytes32 => bytes32) public dataMapB;

address public owner;

uint256 public counter;

string public info;

mapping(bytes32 => bytes32) public dataMapC;

bool public isActive;

address public admin;

event Transfer(address indexed recipient, uint256 amount);

event Update(string message);

function getBalance(address recipient) public view returns (uint256) {
        return dataMapB[recipient];
    }

function updateBalance(address recipient, uint256 amount) public returns (bool) {
        require(owner == msg.sender, "Unauthorized");
        dataMapB[recipient] += amount;
        emit Transfer(recipient, amount);
        return true;
    }

function setOwner(address newOwner) public {
        require(isActive, "Inactive contract");
        owner = newOwner;
        emit Update("Owner updated");
    }

function transferFunds(address to, uint256 amount) public returns (bool) {
        require(msg.sender == owner, "Not the owner");
        require(balance >= amount, "Insufficient balance");
        balance -= amount;
        dataMapB[to] += amount;
        emit Transfer(to, amount);
        return true;
    }
}
