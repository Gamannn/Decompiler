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
    uint256 public unresolved_e775ec02;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_96b10cdf;
    
    
    /// @custom:selector    0x03f9c793
    /// @custom:signature   Unresolved_03f9c793(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_03f9c793(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x51453f9d
    /// @custom:signature   Unresolved_51453f9d() public view returns (uint256)
    function Unresolved_51453f9d() public view returns (uint256) {
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] > block.timestamp);
        require(unresolved_e775ec02 > 0);
        require(unresolved_e775ec02);
        return (block.timestamp - storage_map_b[var_a]) / unresolved_e775ec02;
    }
    
    /// @custom:selector    0x77a86b76
    /// @custom:signature   Unresolved_77a86b76(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_77a86b76(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xa7b7b087
    /// @custom:signature   Unresolved_a7b7b087(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a7b7b087(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
}