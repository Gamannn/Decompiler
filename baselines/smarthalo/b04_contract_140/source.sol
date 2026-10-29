pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public storageMapA;

function getValueFromStorageMap(bytes32 key) public view returns (bytes32) {
        return storageMapA[key];
    }

function setValueInStorageMap(bytes32 key, bytes32 value) public {
        storageMapA[key] = value;
    }
}
