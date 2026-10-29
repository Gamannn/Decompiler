pragma solidity >=0.8.0;

contract OptimizedContract {
uint256 public constant RESOLVED_CONSTANT_ONE = 4;

uint256 public constant RESOLVED_CONSTANT_TWO = 4;

mapping(bytes32 => bytes32) public storageMapA;

function calculateReward(address userAddress) public view returns (uint256) {
        address userVar = userAddress;
        if (RESOLVED_CONSTANT_ONE == 1) {
            uint256 timestampDifference = block.timestamp - uint256(storageMapA[userVar]);
            return (((RESOLVED_CONSTANT_TWO * uint256(storageMapA[userVar])) / 0x64) * timestampDifference) / RESOLVED_CONSTANT_ONE;
        }
    }
}
