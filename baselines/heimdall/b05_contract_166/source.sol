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
    uint256 public unresolved_9c40259b;
    uint256 public unresolved_6b5b625a;
    uint256 public unresolved_3110235a;
    address public unresolved_beb08ab9;
    uint256 public unresolved_ce5f32d2;
    mapping(bytes32 => bytes32) storage_map_d;
    mapping(bytes32 => bytes32) storage_map_f;
    
    
    /// @custom:selector    0xaa66bfb9
    /// @custom:signature   Unresolved_aa66bfb9(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_aa66bfb9(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x0542631b
    /// @custom:signature   Unresolved_0542631b(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0542631b(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0xd1260edd
    /// @custom:signature   Unresolved_d1260edd(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d1260edd(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x6b46c8c3
    /// @custom:signature   Unresolved_6b46c8c3() public view
    function Unresolved_6b46c8c3() public view {
        address var_a = msg.sender;
        require(storage_map_f[var_a]);
        require(storage_map_f[var_a]);
        require((unresolved_9c40259b * storage_map_f[var_a]) / storage_map_f[var_a] == unresolved_9c40259b);
        require(0x0186a0 > 0);
        require(0x0186a0);
        var_a = msg.sender;
        require(!storage_map_f[var_a] > block.timestamp);
        require(unresolved_6b5b625a > 0);
        require(unresolved_6b5b625a);
    }
}