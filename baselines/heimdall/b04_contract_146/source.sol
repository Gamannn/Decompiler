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
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public unresolved_e6193cb9;
    uint256 public unresolved_cab68138;
    uint256 public unresolved_8ac27f5f;
    uint256 public unresolved_f0ea4bfc;
    
    
    /// @custom:selector    0x66b3f6bf
    /// @custom:signature   Unresolved_66b3f6bf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_66b3f6bf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x9d592c66
    /// @custom:signature   Unresolved_9d592c66(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9d592c66(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x8aac1362
    /// @custom:signature   Unresolved_8aac1362(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8aac1362(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
}