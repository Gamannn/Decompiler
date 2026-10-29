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
    
    
    /// @custom:selector    0xdbcbaca4
    /// @custom:signature   Unresolved_dbcbaca4(address arg0) public view returns (bytes memory)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dbcbaca4(address arg0) public view returns (bytes memory) {
        address var_a = address(arg0);
        require((0x05a0 - ((block.number - storage_map_a[var_a]) / 0x04)) < 0);
        var_a = address(arg0);
        return abi.encodePacked(storage_map_a[var_a] / 0x3b9aca00, ((storage_map_a[var_a] * 0x02) - storage_map_a[var_a]) / 0x3b9aca00, storage_map_a[var_a] / 0x3b9aca00, 0, storage_map_a[var_a] / 0x3b9aca00);
        var_a = address(arg0);
        return abi.encodePacked(storage_map_a[var_a] / 0x3b9aca00, ((storage_map_a[var_a] * 0x02) - storage_map_a[var_a]) / 0x3b9aca00, storage_map_a[var_a] / 0x3b9aca00, 0x05a0 - ((block.number - storage_map_a[var_a]) / 0x04), storage_map_a[var_a] / 0x3b9aca00);
    }
}