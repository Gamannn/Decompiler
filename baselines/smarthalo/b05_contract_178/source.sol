pragma solidity >=0.8.0;

contract OptimizedContract {
function calculateValue(address userAddress) public view returns (uint256) {
    uint256 storedValue = storage_map_a[userAddress];
    return (((0x02 * storedValue) / 0x64) * (block.number - storedValue)) / 0x1770;
}

function getStoredValue(address userAddress) public view returns (uint256) {
    uint256 storedValue = storage_map_a[userAddress];
    return storedValue;
}
}
