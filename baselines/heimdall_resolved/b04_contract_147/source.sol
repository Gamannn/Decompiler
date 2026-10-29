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
    address public bountyManager;
    mapping(bytes32 => bytes32) storage_map_a;
    address public ownerWallet;
    uint256 public minimum;
    uint256 public step;
    address public owner;
    
    
    /// @custom:selector    0xc71daccb
    /// @custom:signature   checkBalance() public view
    function checkBalance() public view {
        address var_a = address(msg.sender);
        if (!storage_map_a[var_a] > block.timestamp) {
            if (0x3c) {
                var_a = address(msg.sender);
                if (!storage_map_a[var_a] == 0) {
                    if (storage_map_a[var_a]) {
                        if ((storage_map_a[var_a] * step) / storage_map_a[var_a] == step) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x9d9fcc72
    /// @custom:signature   checkWithdrawals(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkWithdrawals(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public view
    function withdraw() public view {
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        require(0x3c);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        require(storage_map_a[var_a]);
        require((storage_map_a[var_a] * step) / storage_map_a[var_a] == step);
    }
    
    /// @custom:selector    0xf8b2cb4f
    /// @custom:signature   getBalance(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getBalance(address arg0) public view {
        address var_a = address(arg0);
        if (!storage_map_a[var_a] > block.timestamp) {
            if (0x3c) {
                var_a = address(arg0);
                if (!storage_map_a[var_a] == 0) {
                    if (storage_map_a[var_a]) {
                        if ((storage_map_a[var_a] * step) / storage_map_a[var_a] == step) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x835c1154
    /// @custom:signature   checkInvestments(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkInvestments(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
}