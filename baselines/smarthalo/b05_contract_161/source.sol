pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public totalBalance;

mapping(address => uint256) public userBalances;

bool public isActive;

string public contractName;

address public owner;

uint256 public lastUpdated;

uint256 public maxWithdrawal;

uint256 public minWithdrawal;

uint256 public withdrawalLimit;

uint256 public withdrawalCount;

string public description;

event Transfer(address indexed recipient, uint256 amount);

event Withdrawal(address indexed withdrawer, uint256 amount);

function setOwner(address newOwner) public {
        require(msg.sender == owner, "Not authorized");
        owner = newOwner;
    }

function deposit() public payable {
        require(isActive, "Contract is not active");
        require(msg.value > 0, "Deposit amount must be greater than zero");
        userBalances[msg.sender] += msg.value;
        totalBalance += msg.value;
        emit Transfer(msg.sender, msg.value);
    }

function withdraw(uint256 amount) public returns (bool) {
        require(isActive, "Contract is not active");
        require(amount <= userBalances[msg.sender], "Insufficient balance");
        require(amount >= minWithdrawal && amount <= maxWithdrawal, "Amount out of allowed range");
        require(withdrawalCount < withdrawalLimit, "Withdrawal limit reached");

        userBalances[msg.sender] -= amount;
        totalBalance -= amount;
        payable(msg.sender).transfer(amount);
        withdrawalCount++;
        emit Withdrawal(msg.sender, amount);
        return true;
    }

function getBalance(address user) public view returns (uint256) {
        return userBalances[user];
    }

function activate() public {
        require(msg.sender == owner, "Not authorized");
        isActive = true;
    }

function deactivate() public {
        require(msg.sender == owner, "Not authorized");
        isActive = false;
    }

function destroy() public {
        require(msg.sender == owner, "Not authorized");
        selfdestruct(payable(owner));
    }
}
