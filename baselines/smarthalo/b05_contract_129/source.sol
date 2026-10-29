pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public userStorageMap;

mapping(bytes32 => bytes32) public anotherStorageMap;

address public owner;

uint256 public totalBalance;

bool public isActive;

mapping(bytes32 => bytes32) public yetAnotherStorageMap;

mapping(bytes32 => bytes32) public yetYetAnotherStorageMap;

mapping(bytes32 => bytes32) public yetYetYetAnotherStorageMap;

mapping(bytes32 => bytes32) public yetYetYetYetAnotherStorageMap;

mapping(bytes32 => bytes32) public yetYetYetYetYetAnotherStorageMap;

mapping(bytes32 => bytes32) public yetYetYetYetYetYetAnotherStorageMap;

function setActive(bool _isActive) public {
        require(msg.sender == owner);
        isActive = _isActive | (uint248(isActive));
    }

function getUserBalance(address _userAddress) public view returns (uint256) {
        return userStorageMap[_userAddress];
    }

function isActiveCheck() public view returns (bool) {
        return isActive;
    }

function calculateValue(uint256 _input) public pure returns (uint256) {
        return 0x11c37937e08000 * (0x02 ** _input);
    }

function transferFunds(address _userAddress) public payable {
        require(msg.value > 0);
        userStorageMap[msg.sender] += msg.value;
        require(userStorageMap[msg.sender] >= calculateValue(_input));
        userStorageMap[msg.sender] -= calculateValue(_input);
        require(_input < totalBalance);
        require(calculateValue(_input) == userStorageMap[_userAddress]);
        userStorageMap[_userAddress] += calculateValue(_input);
        require(totalBalance >= calculateValue(_input));
        totalBalance -= calculateValue(_input);
        require(!bytes1(isActive));
        totalBalance += 1;
        if (totalBalance > totalBalance + 1) {
            require(totalBalance > totalBalance + 1);
            userStorageMap[totalBalance + 1] = 0;
            require(!(keccak256(abi.encodePacked(totalBalance + 1)) + totalBalance) > ((totalBalance + 1) + keccak256(abi.encodePacked(totalBalance + 1))));
        }
        require(_input < totalBalance);
    }
}
