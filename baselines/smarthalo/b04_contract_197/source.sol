pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public totalBalance;

uint256 public lastTransferAmount;

address public owner;

bool public isActive;

address public feeRecipient;

uint256 public feePercentage;

address public tokenAddress;

bool public isFeeEnabled;

uint256 public transferCount;

mapping(bytes32 => bytes32) public userBalances;

mapping(bytes32 => bytes32) public transactionHistory;

bytes32 public latestTransactionId;

function transferFunds(uint256 amount, address recipient) public {
        require(owner == msg.sender, "Only the owner can transfer funds");
        require(amount > 0, "Amount must be greater than zero");

        uint256 fee = (amount * feePercentage) / 100;
        uint256 netAmount = amount - fee;

        (bool success, ) = recipient.call{value: netAmount}("");
        require(success, "Transfer failed");

        userBalances[msg.sender] -= amount;
        userBalances[recipient] += netAmount;
        if (isFeeEnabled) {
            userBalances[feeRecipient] += fee;
        }

        latestTransactionId = keccak256(abi.encodePacked(msg.sender, recipient, amount, block.timestamp));
        transactionHistory[latestTransactionId] = abi.encodePacked(msg.sender, recipient, amount, fee, block.timestamp);

        transferCount++;
    }

function setFeePercentage(uint256 _percentage) public {
        require(isActive, "Contract is not active");
        require(_percentage <= 100, "Fee percentage cannot exceed 100");

        feePercentage = _percentage;
    }

function toggleFeeCollection(bool enable) public {
        require(owner == msg.sender, "Only the owner can toggle fee collection");
        isFeeEnabled = enable;
    }

function getUserBalance(address user) public view returns (uint256) {
        return userBalances[user];
    }
}
