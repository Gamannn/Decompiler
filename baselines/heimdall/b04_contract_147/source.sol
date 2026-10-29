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
    address public unresolved_b36b9ffd;
    mapping(bytes32 => bytes32) storage_map_a;
    address public unresolved_9335dcb7;
    uint256 public unresolved_52d6804d;
    uint256 public unresolved_e25fe175;
    address public unresolved_8da5cb5b;
    
    
    /// @custom:selector    0xc71daccb
    /// @custom:signature   Unresolved_c71daccb() public view
    function Unresolved_c71daccb() public view {
        address var_a = address(msg.sender);
        if (!storage_map_a[var_a] > block.timestamp) {
            if (0x3c) {
                var_a = address(msg.sender);
                if (!storage_map_a[var_a] == 0) {
                    if (storage_map_a[var_a]) {
                        if ((storage_map_a[var_a] * unresolved_e25fe175) / storage_map_a[var_a] == unresolved_e25fe175) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x9d9fcc72
    /// @custom:signature   Unresolved_9d9fcc72(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9d9fcc72(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public view
    function Unresolved_3ccfd60b() public view {
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        require(0x3c);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        require(storage_map_a[var_a]);
        require((storage_map_a[var_a] * unresolved_e25fe175) / storage_map_a[var_a] == unresolved_e25fe175);
    }
    
    /// @custom:selector    0xf8b2cb4f
    /// @custom:signature   Unresolved_f8b2cb4f(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f8b2cb4f(address arg0) public view {
        address var_a = address(arg0);
        if (!storage_map_a[var_a] > block.timestamp) {
            if (0x3c) {
                var_a = address(arg0);
                if (!storage_map_a[var_a] == 0) {
                    if (storage_map_a[var_a]) {
                        if ((storage_map_a[var_a] * unresolved_e25fe175) / storage_map_a[var_a] == unresolved_e25fe175) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x835c1154
    /// @custom:signature   Unresolved_835c1154(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_835c1154(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
}