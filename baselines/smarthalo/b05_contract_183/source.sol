pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) private userStorageMap;

mapping(address => uint256) private lastInteractionTime;

uint256 private totalBalance;

bool public isActive;

uint256 public maxInteractionInterval;

function canUserInteract(address _user) public view returns (bool) {
        if (lastInteractionTime[_user] == 0 || block.timestamp - lastInteractionTime[_user] > maxInteractionInterval) {
            return true;
        }
        return false;
    }

function updateLastInteraction(address _user) public {
        require(isActive, "Contract is inactive");
        lastInteractionTime[_user] = block.timestamp;
    }

function depositFunds(uint256 _amount) public payable {
        require(canUserInteract(msg.sender), "Cannot interact at this time");
        totalBalance += _amount;
        lastInteractionTime[msg.sender] = block.timestamp;
    }

function withdrawFunds(uint256 _amount) public {
        require(canUserInteract(msg.sender), "Cannot interact at this time");
        require(totalBalance >= _amount, "Insufficient balance");
        totalBalance -= _amount;
        payable(msg.sender).transfer(_amount);
        lastInteractionTime[msg.sender] = block.timestamp;
    }

function getBalance() public view returns (uint256) {
        return totalBalance;
    }
}
