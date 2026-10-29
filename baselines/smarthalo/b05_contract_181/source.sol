pragma solidity >=0.8.0;

contract OptimizedContract {
mapping(bytes32 => bytes32) public storageMapC;

address public unresolvedAddress;

uint256 public unresolvedUint256A;

uint256 public unresolvedUint256B;

uint256 public unresolvedUint256C;

uint256 public unresolvedUint256D;

function getStorageValue(address arg0) public view returns (address) {
    address varB = address(arg0);
    return address(storageMapC[varB]);
}

function getStorageValueAsUint(address arg0) public view returns (uint256) {
    address varB = address(arg0);
    return uint256(storageMapC[varB]);
}

function getStorageValueAsUint256(address arg0) public view returns (uint256) {
    address varB = address(arg0);
    return uint256(storageMapC[varB]);
}
}
