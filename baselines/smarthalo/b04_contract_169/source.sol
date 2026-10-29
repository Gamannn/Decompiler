pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public lastUpdatedTime;

mapping(bytes32 => bytes32) public userStorageMap;

string public contractName;

uint256 public totalDeposits;

uint256 public maxDepositLimit;

address public owner;

bool public isActive;

uint256 public feeMultiplier;

address public feeRecipient;

uint256 public totalFeesCollected;

mapping(address => uint256) public userBalances;

event DepositMade(address indexed user, uint256 amount);

event WithdrawalRequested(address indexed user, uint256 amount);

function getUserBalance(address user) public view returns (uint256) {
        return userBalances[user];
    }

function isActiveContract() public view returns (bool) {
        return isActive;
    }

function deposit(uint256 amount) public payable {
        require(isActive, "Contract is not active");
        require(amount > 0, "Deposit amount must be greater than zero");

        userBalances[msg.sender] += amount;
        totalDeposits += amount;
        totalFeesCollected += (amount * feeMultiplier);

        emit DepositMade(msg.sender, amount);
    }

function withdraw(uint256 amount) public {
        require(isActive, "Contract is not active");
        require(userBalances[msg.sender] >= amount, "Insufficient balance");

        userBalances[msg.sender] -= amount;
        totalDeposits -= amount;
        totalFeesCollected -= (amount * feeMultiplier);

        payable(msg.sender).transfer(amount);
        emit WithdrawalRequested(msg.sender, amount);
    }

function setActivityStatus(bool newState) public {
        require(msg.sender == owner, "Only the owner can update the contract status");
        isActive = newState;
    }
}
