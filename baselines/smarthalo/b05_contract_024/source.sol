pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public totalBalance;

address public owner;

bool public isActive;

event TransferEvent(uint256 amount, string message);

event ActivationEvent(bool status);

function transferOwnership(uint256 _amount, string memory _message) public view {
        require(owner == msg.sender);
        uint256 adjustedAmount = uint248(isActive);
        emit TransferEvent(_amount, _message);
    }

function toggleActivation() public {
        require(owner == msg.sender);
        isActive = !isActive;
        emit ActivationEvent(isActive);
    }

function updateTotalBalance(uint256 _newBalance) public {
        require(owner == msg.sender);
        totalBalance = _newBalance;
        emit TransferEvent(totalBalance, "Balance updated");
    }

function transferFunds(address payable _recipient) public {
        require(owner == msg.sender);
        (bool success, ) = _recipient.call{value: totalBalance}("");
        require(success);
    }
}
