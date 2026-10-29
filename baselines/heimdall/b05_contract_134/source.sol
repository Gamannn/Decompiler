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
    uint256 public constant unresolved_c57981b5 = 4;
    uint256 public constant unresolved_4469ed14 = 4;
    
    mapping(bytes32 => bytes32) storage_map_a;
    
    
    /// @custom:selector    0x8a93dbdf
    /// @custom:signature   Unresolved_8a93dbdf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8a93dbdf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (0x015180) {
            return (((0x04 * storage_map_a[var_a]) / 0x64) * (block.timestamp - storage_map_a[var_a])) / 0x015180;
        }
    }
}