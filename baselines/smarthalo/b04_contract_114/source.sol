pragma solidity >=0.8.0;

contract OptimizedContract {
bytes32 public totalBalance;

mapping(address => bytes32) public userBalances;

bool public isActive;

uint256 public transactionFee;

mapping(address => bytes32) public userTransactions;

address public owner;

bytes32 public lastTransactionId;

event Transfer(address indexed sender, address indexed recipient, uint256 amount);

function transferFunds(address recipient, uint256 amount) public returns (uint256) {
        address sender = msg.sender;
        require(userBalances[sender] >= amount, "Insufficient balance");
        userBalances[sender] -= amount;
        userBalances[recipient] += amount;
        emit Transfer(sender, recipient, amount);
        return userBalances[recipient];
    }

function setTransactionFee(uint256 fee) public {
        require(msg.sender == owner, "Unauthorized");
        transactionFee = fee;
    }

function deposit() public payable {
        userBalances[msg.sender] += msg.value;
    }

function withdraw(uint256 amount) public {
        require(userBalances[msg.sender] >= amount, "Insufficient balance");
        userBalances[msg.sender] -= amount;
        payable(msg.sender).transfer(amount);
    }

function checkBalance(address user) public view returns (uint256) {
        return userBalances[user];
    }
}
