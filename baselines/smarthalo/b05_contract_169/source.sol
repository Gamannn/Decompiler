pragma solidity >=0.8.0;

contract OptimizedContract {
bytes32 public totalBalance;

address public owner;

mapping(address => uint256) public userBalances;

mapping(address => bool) public userFlags;

event Transfer(address indexed sender, address indexed recipient, uint256 amount);

function transferFunds(address recipient, uint256 amount) public returns (bool) {
        require(amount > 0, "Amount must be greater than zero");
        require(userBalances[msg.sender] >= amount, "Insufficient balance");

        userBalances[msg.sender] -= amount;
        userBalances[recipient] += amount;

        emit Transfer(msg.sender, recipient, amount);

        return true;
    }

function setFlag(address user) public {
        userFlags[user] = true;
    }

function hasFlag(address user) public view returns (bool) {
        return userFlags[user];
    }

function deposit(uint256 amount) public payable {
        require(msg.value == amount, "Incorrect amount sent");
        userBalances[msg.sender] += amount;
        totalBalance += amount;
    }

function withdraw(uint256 amount) public {
        require(userBalances[msg.sender] >= amount, "Insufficient balance");
        userBalances[msg.sender] -= amount;
        totalBalance -= amount;
        payable(msg.sender).transfer(amount);
    }
}
