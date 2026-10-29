pragma solidity >=0.8.0;

contract OptimizedContract {
address public owner;

address public targetContract;

uint256 public balanceThreshold;

event TransferEvent(address indexed sender, address indexed receiver);

function transferFunds(address recipient, uint256 amount) public returns (bool) {
        require(owner == msg.sender, "Not authorized");
        require(targetContract.code.length != 0, "Target contract must be deployed");

        (bool success, ) = targetContract.call{value: amount}("");
        return success;
    }

function updateTargetContract(address newAddress) public {
        require(owner == msg.sender, "Not authorized");
        targetContract = newAddress;
    }

function setBalanceThreshold(uint256 newThreshold) public {
        require(owner == msg.sender, "Not authorized");
        balanceThreshold = newThreshold;
    }

function checkBalanceExceedsThreshold() public view returns (bool) {
        return address(this).balance > balanceThreshold;
    }

function transferAndSetThreshold(address recipient, uint256 amount) public returns (bool) {
        require(owner == msg.sender, "Not authorized");
        require(targetContract.code.length != 0, "Target contract must be deployed");

        (bool success, ) = targetContract.call{value: amount}("");
        if (success) {
            balanceThreshold += amount;
        }
        return success;
    }
}
