pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public totalBalance;

uint256 public lastTransferAmount;

uint256 public transferCount;

uint256 public lastTransferTimestamp;

address public owner;

uint256 public transferFee;

uint256 public balanceThreshold;

address public feeRecipient;

uint256 public maxTransferLimit;

mapping(address => uint256) public userBalances;

event TransferEvent(uint256 timestamp, uint256 amount);

function transfer(address recipient, uint256 amount) public {
        require(msg.sender == owner);

        userBalances[msg.sender] -= amount;

        userBalances[recipient] += amount;

        require(amount <= maxTransferLimit);

        if (amount > transferFee) {
            uint256 fee = amount * transferFee / 100;
            userBalances[feeRecipient] += fee;
            amount -= fee;
        }

        emit TransferEvent(block.timestamp, amount);

        lastTransferAmount = amount;
        lastTransferTimestamp = block.timestamp;
        transferCount++;
    }

function setTransferFee(uint256 _transferFee) public {
        require(msg.sender == owner);
        transferFee = _transferFee;
    }

function setMaxTransferLimit(uint256 _maxTransferLimit) public {
        require(msg.sender == owner);
        maxTransferLimit = _maxTransferLimit;
    }

function getUserBalance(address user) public view returns (uint256) {
        return userBalances[user];
    }
}
