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
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    bytes32 store_a;
    uint256 public unresolved_50c4ebc4;
    address store_b;
    address public unresolved_280a3382;
    
    event Event_a48e1ff7();
    event Event_f61ff377();
    
    /// @custom:selector    0x0812cfbf
    /// @custom:signature   Unresolved_0812cfbf(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0812cfbf(address arg0) public {
        if (address(store_a) == (address(msg.sender))) {
            if (!(address(store_b)) == (address(msg.sender))) {
                address var_a = address(arg0);
                storage_map_c[var_a] = 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
            }
        }
    }
    
    /// @custom:selector    0x3f4e95d7
    /// @custom:signature   Unresolved_3f4e95d7(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3f4e95d7(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x2d20fbf3
    /// @custom:signature   Unresolved_2d20fbf3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2d20fbf3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x36199817
    /// @custom:signature   Unresolved_36199817(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_36199817(uint256 arg0) public {
        if (!(address(store_a)) == (address(msg.sender))) {
            if (!unresolved_50c4ebc4) {
                if (!arg0 < unresolved_50c4ebc4) {
                    unresolved_50c4ebc4 = arg0;
                    if (unresolved_50c4ebc4) {
                        unresolved_50c4ebc4 = arg0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x111b30a7
    /// @custom:signature   Unresolved_111b30a7(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_111b30a7(address arg0) public {
        if (!(address(store_a)) == (address(msg.sender))) {
            unresolved_280a3382 = (address(arg0)) | (uint96(unresolved_280a3382));
        }
    }
    
    /// @custom:selector    0x66de84ec
    /// @custom:signature   Unresolved_66de84ec() public
    function Unresolved_66de84ec() public {
        address var_a = address(msg.sender);
        if (!storage_map_c[var_a] > 0) {
            if (!block.timestamp > unresolved_50c4ebc4) {
                var_a = address(msg.sender);
                storage_map_c[var_a] = 0;
                emit Event_a48e1ff7(address(msg.sender), storage_map_c[var_a]);
                (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a]);
            }
        }
    }
    
    /// @custom:selector    0x68be948d
    /// @custom:signature   Unresolved_68be948d(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_68be948d(address arg0) public {
        if (!(address(store_a)) == (address(msg.sender))) {
            store_b = (address(arg0)) | (uint96(store_b));
        }
    }
    
    /// @custom:selector    0x3ad9248c
    /// @custom:signature   Unresolved_3ad9248c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3ad9248c(address arg0) public {
        address var_a = address(msg.sender);
        if (!storage_map_c[var_a] > 0) {
            var_a = address(arg0);
            if (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == storage_map_c[var_a]) {
                if (!0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == storage_map_c[var_a]) {
                    var_a = address(msg.sender);
                    storage_map_c[var_a] = 0;
                    var_a = address(arg0);
                    if (!0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == storage_map_c[var_a]) {
                        var_a = address(arg0);
                        storage_map_c[var_a] = storage_map_c[var_a] + storage_map_c[var_a];
                        emit Event_f61ff377(address(arg0), storage_map_c[var_a], storage_map_c[var_a] + storage_map_c[var_a]);
                        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_c[var_a]);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x7db91595
    /// @custom:signature   Unresolved_7db91595() public payable
    function Unresolved_7db91595() public payable {
        if (!(address(unresolved_280a3382)) == (address(msg.sender))) {
            address var_a = address(tx.origin);
            storage_map_c[var_a] = msg.value + storage_map_c[var_a];
        }
    }
}