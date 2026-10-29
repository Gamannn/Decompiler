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
    mapping(bytes32 => bytes32) storage_map_e;
    address public unresolved_8f84aa09;
    uint256 public unresolved_f3f7d633;
    uint256 public unresolved_f488fdd0;
    
    
    /// @custom:selector    0x7960eff8
    /// @custom:signature   Unresolved_7960eff8(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7960eff8(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xe3d670d7
    /// @custom:signature   Unresolved_e3d670d7(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e3d670d7(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x8090114f
    /// @custom:signature   Unresolved_8090114f() public view returns (uint256)
    function Unresolved_8090114f() public view returns (uint256) {
        if (address(this).balance < 0) {
            return 0;
            return 0x18;
        }
    }
    
    /// @custom:selector    0x7c67a3e2
    /// @custom:signature   Unresolved_7c67a3e2(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7c67a3e2(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x6b46c8c3
    /// @custom:signature   Unresolved_6b46c8c3() public view
    function Unresolved_6b46c8c3() public view {
        if (address(this).balance < 0) {
            address var_a = msg.sender;
            if (!storage_map_e[var_a] > block.timestamp) {
                if (unresolved_f488fdd0) {
                    var_a = msg.sender;
                    if (storage_map_e[var_a]) {
                        if (storage_map_e[var_a]) {
                            if ((0 * storage_map_e[var_a]) / storage_map_e[var_a] == 0) {
                                if (0x03e8) {
                                    var_a = msg.sender;
                                    if ((0 * storage_map_e[var_a]) / 0x03e8) {
                                        if ((0 * storage_map_e[var_a]) / 0x03e8) {
                                            if (((block.timestamp - storage_map_e[var_a]) / unresolved_f488fdd0) * ((0 * storage_map_e[var_a]) / 0x03e8) / ((0 * storage_map_e[var_a]) / 0x03e8) == ((block.timestamp - storage_map_e[var_a]) / unresolved_f488fdd0)) {
                                                if (0x18) {
                                                    var_a = msg.sender;
                                                    if (!storage_map_e[var_a] > block.timestamp) {
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4883c329
    /// @custom:signature   Unresolved_4883c329(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4883c329(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
}