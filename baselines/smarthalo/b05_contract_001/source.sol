pragma solidity >=0.8.0;

contract OptimizedContract {
address public owner;

address public targetAddress;

uint256 public balanceThreshold;

uint256 public transferAmount;

uint256 public maxTransferLimit;

address public feeRecipient;

uint256 public feeAmount;

event TransferCompleted(address indexed recipient, uint256 amount);

function transferFunds(address _target) public {
        require(msg.sender == owner, "Not authorized");
        require(address(this).balance > balanceThreshold, "Insufficient balance");

        (bool success, ) = _target.call{value: transferAmount}("");
        require(success, "Transfer failed");

        emit TransferCompleted(_target, transferAmount);
    }

function setTargetAddress(address _newTarget) public {
        require(msg.sender == owner, "Not authorized");
        targetAddress = _newTarget;
    }

function setBalanceThreshold(uint256 _newThreshold) public {
        require(msg.sender == owner, "Not authorized");
        balanceThreshold = _newThreshold;
    }

function setTransferAmount(uint256 _newAmount) public {
        require(msg.sender == owner, "Not authorized");
        transferAmount = _newAmount;
    }

function setMaxTransferLimit(uint256 _newLimit) public {
        require(msg.sender == owner, "Not authorized");
        maxTransferLimit = _newLimit;
    }

function setFeeRecipient(address _newFeeRecipient) public {
        require(msg.sender == owner, "Not authorized");
        feeRecipient = _newFeeRecipient;
    }

function setFeeAmount(uint256 _newFeeAmount) public {
        require(msg.sender == owner, "Not authorized");
        feeAmount = _newFeeAmount;
    }
}
