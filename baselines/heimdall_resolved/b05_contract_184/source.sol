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
    uint256 public constant marketingAddress = 717812326215191816029246759956753368881748117654;
    
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public totalDepositedWei;
    uint256 public totalWithdrewWei;
    
    
    /// @custom:selector    0x1b68adff
    /// @custom:signature   userDividendsWei(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function userDividendsWei(address arg0) public view {
        var_a = address(arg0);
        if (!storage_map_a[var_a] == 0) {
            if (storage_map_a[var_a]) {
                if ((storage_map_a[var_a] * 0x04) / storage_map_a[var_a] == 0x04) {
                    if (0x64) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xee1596e5
    /// @custom:signature   userReferralsWei(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function userReferralsWei(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xc8d1c6cf
    /// @custom:signature   userDepositedWei(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function userDepositedWei(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xfc4fcc5a
    /// @custom:signature   userWithdrewWei(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function userWithdrewWei(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
}