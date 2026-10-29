pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public userMap;

address public owner;

address public admin;

address public manager;

uint256 public lastActionTime;

bytes32 public actionHash;

address public treasury;

mapping(bytes32 => bytes32) public eventLog;

uint256 public deadline;

event ActionCompleted(address indexed user, bytes32 indexed hash);

function addUser(address userAddress) public {
        require(owner == msg.sender);
        require(userMap[userAddress] == bytes32(0));
        userMap[userAddress] = keccak256(abi.encodePacked(userAddress, block.timestamp));
    }

function setDeadline(uint256 newDeadline) public {
        require(admin == msg.sender);
        deadline = newDeadline;
    }

function completeAction(bytes32 actionData) public payable {
        require(msg.value > 0);
        require(deadline > block.timestamp);
        require(lastActionTime + lastActionTime <= block.timestamp);

        uint256 actionId = uint256(actionData);
        require(userMap[msg.sender] != bytes32(0));
        require(eventLog[actionId] == bytes32(0));

        eventLog[actionId] = actionData;
        lastActionTime = block.timestamp;

        (bool success, ) = treasury.call{value: msg.value}("");
        require(success);

        emit ActionCompleted(msg.sender, actionData);
    }
}
