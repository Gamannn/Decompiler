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
    
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(tx.origin) == (address(msg.sender)), "calling from smart is not allowed");
        address var_f = address(msg.sender);
        require((block.number - storage_map_a[var_f]) > 0x64);
        var_f = address(msg.sender);
        require(0x64);
        require(!(storage_map_a[var_f] * (0x64 + (block.number - storage_map_a[var_f])) / 0x64) > 0);
        require((storage_map_a[var_f] * (0x64 + (block.number - storage_map_a[var_f])) / 0x64) > (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_f] * (0x64 + (block.number - storage_map_a[var_f])) / 0x64);
        var_f = address(msg.sender);
        storage_map_a[var_f] = 0;
        if (!(storage_map_a[var_f] * (0x64 + (block.number - storage_map_a[var_f])) / 0x64) > 0) {
        }
    }
}