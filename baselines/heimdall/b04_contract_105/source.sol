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
    uint256 public unresolved_2e9392bb;
    bytes32 store_e;
    bool public unresolved_158ef93e;
    uint256 public unresolved_93bc771a;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public unresolved_fb05594f;
    mapping(bytes32 => bytes32) storage_map_c;
    bytes32 store_f;
    uint256 public unresolved_732e77d0;
    
    
    /// @custom:selector    0x3b653755
    /// @custom:signature   Unresolved_3b653755(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3b653755(uint256 arg0) public payable {
        require(!unresolved_2e9392bb);
        unresolved_158ef93e = 0x01 | (uint248(unresolved_158ef93e));
        unresolved_2e9392bb = arg0;
    }
    
    /// @custom:selector    0x43ce7422
    /// @custom:signature   Unresolved_43ce7422() public view returns (uint256)
    function Unresolved_43ce7422() public view returns (uint256) {
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (unresolved_732e77d0 < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (block.timestamp - storage_map_c[var_a]) {
                    if (!(0 + storage_map_c[var_a]) < storage_map_c[var_a]) {
                        return 0 + storage_map_c[var_a];
                        if (block.timestamp - storage_map_c[var_a]) {
                            if (storage_map_c[var_a] * (block.timestamp - storage_map_c[var_a]) / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                                if (unresolved_732e77d0) {
                                    if (unresolved_732e77d0) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4f74acfe
    /// @custom:signature   Unresolved_4f74acfe() public view
    function Unresolved_4f74acfe() public view {
        require(bytes1(unresolved_158ef93e));
        if (!msg.value > (address(this).balance)) {
            if (store_e) {
                if (store_e) {
                    if (((unresolved_2e9392bb * store_e) / store_e) == unresolved_2e9392bb) {
                        if (store_e) {
                            if (store_e) {
                                if ((((address(this).balance - msg.value) * store_e) / store_e) == (address(this).balance - msg.value)) {
                                    if (store_f) {
                                        if (store_f) {
                                            if (((msg.value * store_f) / store_f) == msg.value) {
                                                if (!((msg.value * store_f) + ((address(this).balance - msg.value) * store_e)) < ((address(this).balance - msg.value) * store_e)) {
                                                    if (msg.value) {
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
    
    /// @custom:selector    0x3bc0461a
    /// @custom:signature   Unresolved_3bc0461a(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3bc0461a(uint256 arg0) public pure returns (uint256) {
        if (arg0) {
            if (arg0) {
                if (((0x04 * arg0) / arg0) == 0x04) {
                    if (0x64) {
                        return (0x04 * arg0) / 0x64;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x23b3c771
    /// @custom:signature   Unresolved_23b3c771() public
    function Unresolved_23b3c771() public {
        require(bytes1(unresolved_158ef93e));
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = block.timestamp;
        storage_map_c[var_a] = unresolved_fb05594f;
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   Unresolved_12065fe0() public view returns (uint256)
    function Unresolved_12065fe0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x26fd8422
    /// @custom:signature   Unresolved_26fd8422(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_26fd8422(uint256 arg0, uint256 arg1) public view {
        if (store_e) {
            if (store_e) {
                if (((unresolved_2e9392bb * store_e) / store_e) == unresolved_2e9392bb) {
                    if (store_e) {
                        if (store_e) {
                            if (((arg1 * store_e) / store_e) == arg1) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (arg1 * store_e)) < (arg1 * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0x3ec862a8
    /// @custom:signature   Unresolved_3ec862a8(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3ec862a8(address arg0) public view {
        require(bytes1(unresolved_158ef93e));
        address var_a = address(msg.sender);
        if (address(storage_map_c[var_a])) {
            if (address(storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (!storage_map_c[var_a] > block.timestamp) {
                    if (unresolved_732e77d0 < (block.timestamp - storage_map_c[var_a])) {
                        var_a = address(msg.sender);
                        if (unresolved_732e77d0) {
                            if (unresolved_732e77d0) {
                                if (((storage_map_c[var_a] * unresolved_732e77d0) / unresolved_732e77d0) == storage_map_c[var_a]) {
                                    if (!((storage_map_c[var_a] * unresolved_732e77d0) + storage_map_c[var_a]) < storage_map_c[var_a]) {
                                        if (unresolved_732e77d0) {
                                            var_a = address(msg.sender);
                                            if (address(storage_map_c[var_a]) == (address(msg.sender))) {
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
    
    /// @custom:selector    0x8e316327
    /// @custom:signature   Unresolved_8e316327(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8e316327(uint256 arg0) public view {
        if (store_e) {
            if (store_e) {
                if (((address(this).balance * store_e) / store_e) == (address(this).balance)) {
                    if (store_e) {
                        if (store_e) {
                            if (((unresolved_2e9392bb * store_e) / store_e) == unresolved_2e9392bb) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (unresolved_2e9392bb * store_e)) < (unresolved_2e9392bb * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0x98a26497
    /// @custom:signature   Unresolved_98a26497() public payable
    function Unresolved_98a26497() public payable {
        require(address(unresolved_158ef93e / 0x0100) == (address(msg.sender)));
        require(unresolved_93bc771a > 0);
        (bool success, bytes memory ret0) = address(unresolved_158ef93e / 0x0100).transfer(unresolved_93bc771a);
        unresolved_93bc771a = 0;
    }
    
    /// @custom:selector    0x7e56fde5
    /// @custom:signature   Unresolved_7e56fde5(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7e56fde5(uint256 arg0) public view {
        if (store_e) {
            if (store_e) {
                if (((unresolved_2e9392bb * store_e) / store_e) == unresolved_2e9392bb) {
                    if (store_e) {
                        if (store_e) {
                            if (((address(this).balance * store_e) / store_e) == (address(this).balance)) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (address(this).balance * store_e)) < (address(this).balance * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0x229824c4
    /// @custom:signature   Unresolved_229824c4(uint256 arg0, uint256 arg1, uint256 arg2) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_229824c4(uint256 arg0, uint256 arg1, uint256 arg2) public view {
        if (store_e) {
            if (store_e) {
                if (((arg2 * store_e) / store_e) == arg2) {
                    if (store_e) {
                        if (store_e) {
                            if (((arg1 * store_e) / store_e) == arg1) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (arg1 * store_e)) < (arg1 * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0xd7c8843b
    /// @custom:signature   Unresolved_d7c8843b(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d7c8843b(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (unresolved_732e77d0 < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(arg0);
                if (unresolved_732e77d0) {
                    if (unresolved_732e77d0) {
                        if (((storage_map_c[var_a] * unresolved_732e77d0) / unresolved_732e77d0) == storage_map_c[var_a]) {
                            return storage_map_c[var_a] * unresolved_732e77d0;
                            return 0;
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xc2127e03
    /// @custom:signature   Unresolved_c2127e03() public view returns (uint256)
    function Unresolved_c2127e03() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x3955f0fe
    /// @custom:signature   Unresolved_3955f0fe() public view
    function Unresolved_3955f0fe() public view {
        require(bytes1(unresolved_158ef93e));
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (unresolved_732e77d0 < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (unresolved_732e77d0) {
                    if (unresolved_732e77d0) {
                        if (((storage_map_c[var_a] * unresolved_732e77d0) / unresolved_732e77d0) == storage_map_c[var_a]) {
                            if (!((storage_map_c[var_a] * unresolved_732e77d0) + storage_map_c[var_a]) < storage_map_c[var_a]) {
                                if (store_e) {
                                    if (store_e) {
                                        if (((address(this).balance * store_e) / store_e) == (address(this).balance)) {
                                            if (store_e) {
                                                if (store_e) {
                                                    if (((unresolved_2e9392bb * store_e) / store_e) == unresolved_2e9392bb) {
                                                        if (store_f) {
                                                            if (store_f) {
                                                                if ((((storage_map_c[var_a] * unresolved_732e77d0) + storage_map_c[var_a] * store_f) / store_f) == ((storage_map_c[var_a] * unresolved_732e77d0) + storage_map_c[var_a])) {
                                                                    if (!(((storage_map_c[var_a] * unresolved_732e77d0) + storage_map_c[var_a] * store_f) + (unresolved_2e9392bb * store_e)) < (unresolved_2e9392bb * store_e)) {
                                                                        if ((storage_map_c[var_a] * unresolved_732e77d0) + storage_map_c[var_a]) {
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
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x72670361
    /// @custom:signature   Unresolved_72670361(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_72670361(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x7e2cb974
    /// @custom:signature   Unresolved_7e2cb974(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7e2cb974(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   Unresolved_9ca423b3(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9ca423b3(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_i[var_b]);
    }
    
    /// @custom:selector    0x467ece79
    /// @custom:signature   Unresolved_467ece79(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_467ece79(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
}