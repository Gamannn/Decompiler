// SPDX-License-Identifier: MIT
pragma solidity >=0.8.0;

/// @title            Decompiled Contract
/// @author           Jonathan Becker <jonathan@jbecker.dev>
/// @custom:version   heimdall-rs v0.9.2
///
/// @notice           This contract was decompiled using the heimdall-rs decompiler.
///                     It was generated directly by tracing the EVM opcodes from this contract.
///                     As a result, it may not compile or even be valid solidity code.
///                     Despite this, it should be obvious what each function does. Overall
///                     logic should have been preserved throughout decompiling.
///
/// @custom:github    You can find the open-source decompiler here:
///                       https://heimdall.rs

contract DecompiledContract {
    mapping(bytes32 => bytes32) storage_map_c;
    address public lastWinner;
    address public owner;
    address public contractAddress;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public currentBet;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x55ec671a
    /// @custom:signature   canBet() public view returns (bytes memory)
    function canBet() public view returns (bytes memory) {
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] < storage_map_c[var_a]) {
            return abi.encodePacked(0x01, storage_map_c[var_a], address(lastWinner));
            return abi.encodePacked(0, storage_map_c[var_a], address(lastWinner));
        }
    }
    
    /// @custom:selector    0x10fe7c48
    /// @custom:signature   placeBet(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function placeBet(uint256 arg0) public payable {
        var_a = address(msg.sender);
        require(storage_map_c[var_a] < storage_map_c[var_a]);
        var_a = address(contractAddress);
        require(storage_map_c[var_a] < 0x64);
        require(msg.value == currentBet);
        require(!arg0 > 0);
        require(arg0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        var_a = address(contractAddress);
        var_b = 0x01;
        storage_map_c[var_a] = var_b + storage_map_c[var_a];
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a];
        require(block.timestamp);
        var_a = address(contractAddress);
        storage_map_c[var_a] = (keccak256(var_d) / block.timestamp) + storage_map_c[var_a];
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a];
        var_a = storage_map_c[var_a];
        storage_map_c[var_a] = (address(msg.sender)) | (uint96(storage_map_c[var_a]));
        var_a = address(contractAddress);
        require(!storage_map_c[var_a] == storage_map_c[var_a]);
        var_a = address(contractAddress);
        storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
        var_a = address(contractAddress);
        require(0x64);
        var_a = (keccak256(var_d) % 0x64) + 0x01;
        (bool success, bytes memory ret0) = address(storage_map_c[var_a]).transfer(0x63 * currentBet);
        (bool success, bytes memory ret0) = address(owner).transfer(currentBet);
        lastWinner = (address(storage_map_c[var_a])) | (uint96(lastWinner));
        var_a = address(contractAddress);
        storage_map_c[var_a] = 0;
        var_a = address(contractAddress);
        storage_map_c[var_a] = 0;
    }
    
    /// @custom:selector    0x0ca1a6a0
    /// @custom:signature   currentPlayersRequired(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function currentPlayersRequired(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0x6246d7fb
    /// @custom:signature   playerCount(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function playerCount(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xedd7bb75
    /// @custom:signature   changeBet(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeBet(uint256 arg0) public {
        address var_a = address(contractAddress);
        require(!storage_map_c[var_a]);
        require(address(owner) == (address(msg.sender)));
        currentBet = arg0;
    }
    
    /// @custom:selector    0x65704506
    /// @custom:signature   currentGame(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function currentGame(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(address(arg0));
        emit OwnershipTransferred(address(owner), address(arg0));
        owner = (address(arg0)) | (uint96(owner));
    }
}