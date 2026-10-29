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
    uint256 public unresolved_e56a9973;
    bytes32 store_e;
    address public unresolved_e309f318;
    uint256 public unresolved_2643fc13;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public unresolved_2becb6f7;
    mapping(bytes32 => bytes32) storage_map_c;
    bytes32 store_f;
    uint256 public unresolved_ee60bfd0;
    
    
    /// @custom:selector    0x3b653755
    /// @custom:signature   Unresolved_3b653755(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3b653755(uint256 arg0) public payable {
        require(unresolved_e56a9973 == 0);
        unresolved_e309f318 = (0x01 * 0x01) | (uint248(unresolved_e309f318));
        unresolved_e56a9973 = arg0;
    }
    
    /// @custom:selector    0xd33c0a4d
    /// @custom:signature   Unresolved_d33c0a4d() public view returns (uint256)
    function Unresolved_d33c0a4d() public view returns (uint256) {
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (unresolved_ee60bfd0 < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                    if (!(storage_map_c[var_a] + 0) < storage_map_c[var_a]) {
                        return storage_map_c[var_a] + 0;
                        if (block.timestamp - storage_map_c[var_a]) {
                            if ((block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a] / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                                if (!unresolved_ee60bfd0 == 0) {
                                    if (unresolved_ee60bfd0) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x365f6e9f
    /// @custom:signature   Unresolved_365f6e9f(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_365f6e9f(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (unresolved_ee60bfd0 < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(arg0);
                if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                    return 0;
                    if (block.timestamp - storage_map_c[var_a]) {
                        if ((block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a] / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                            return (block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a];
                            if (!unresolved_ee60bfd0 == 0) {
                                if (unresolved_ee60bfd0) {
                                    return 0;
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
        if (!arg0 == 0) {
            if (arg0) {
                if (((arg0 * 0x04) / arg0) == 0x04) {
                    if (0x64) {
                        return (arg0 * 0x04) / 0x64;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xdc61164d
    /// @custom:signature   Unresolved_dc61164d() public view returns (uint256)
    function Unresolved_dc61164d() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xb86c6b7b
    /// @custom:signature   Unresolved_b86c6b7b(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b86c6b7b(uint256 arg0, uint256 arg1) public view {
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * unresolved_e56a9973) / store_e) == unresolved_e56a9973) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * arg1) / store_e) == arg1) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * arg1) + (store_f * arg0)) < (store_e * arg1)) {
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
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   Unresolved_12065fe0() public view returns (uint256)
    function Unresolved_12065fe0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xe6b827a6
    /// @custom:signature   Unresolved_e6b827a6() public
    function Unresolved_e6b827a6() public {
        require(bytes1(unresolved_e309f318 / 0x01));
        require(!(address(msg.sender)) == (address(unresolved_e309f318 / 0x0100)));
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a] < unresolved_2643fc13);
        var_a = address(msg.sender);
        require(!unresolved_2643fc13 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - unresolved_2643fc13;
        var_a = address(msg.sender);
        unresolved_2643fc13 = storage_map_c[var_a];
        unresolved_e309f318 = (address(msg.sender) * 0x0100) | (uint96(unresolved_e309f318));
    }
    
    /// @custom:selector    0x0991bb09
    /// @custom:signature   Unresolved_0991bb09(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0991bb09(address arg0) public view {
        require(bytes1(unresolved_e309f318 / 0x01));
        address var_a = address(msg.sender);
        if (!(address(storage_map_c[var_a] / 0x01)) == 0) {
            if (!(address(storage_map_c[var_a] / 0x01)) == 0) {
                var_a = address(msg.sender);
                if (!storage_map_c[var_a] > block.timestamp) {
                    if (unresolved_ee60bfd0 < (block.timestamp - storage_map_c[var_a])) {
                        var_a = address(msg.sender);
                        if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                            if (!(storage_map_c[var_a] + 0) < storage_map_c[var_a]) {
                                if (unresolved_ee60bfd0) {
                                    if (block.timestamp - storage_map_c[var_a]) {
                                        if ((block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a] / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                                            if (!unresolved_ee60bfd0 == 0) {
                                                if (unresolved_ee60bfd0) {
                                                    var_a = address(msg.sender);
                                                    if (address(storage_map_c[var_a] / 0x01) == (address(msg.sender))) {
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
    
    /// @custom:selector    0x1df73f51
    /// @custom:signature   Unresolved_1df73f51() public payable
    function Unresolved_1df73f51() public payable {
        require(bytes1(unresolved_e309f318 / 0x01));
        require(msg.value == 0x038d7ea4c68000);
        (bool success, bytes memory ret0) = address(unresolved_e309f318 / 0x0100).transfer(msg.value);
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = block.timestamp;
        var_a = address(msg.sender);
        storage_map_c[var_a] = unresolved_2becb6f7;
    }
    
    /// @custom:selector    0x229824c4
    /// @custom:signature   Unresolved_229824c4(uint256 arg0, uint256 arg1, uint256 arg2) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_229824c4(uint256 arg0, uint256 arg1, uint256 arg2) public view {
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * arg2) / store_e) == arg2) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * arg1) / store_e) == arg1) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * arg1) + (store_f * arg0)) < (store_e * arg1)) {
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
    
    /// @custom:selector    0x5e05e84d
    /// @custom:signature   Unresolved_5e05e84d() public view
    function Unresolved_5e05e84d() public view {
        require(bytes1(unresolved_e309f318 / 0x01));
        if (!msg.value > (address(this).balance)) {
            if (!store_e == 0) {
                if (store_e) {
                    if (((store_e * unresolved_e56a9973) / store_e) == unresolved_e56a9973) {
                        if (!store_e == 0) {
                            if (store_e) {
                                if (((store_e * (address(this).balance - msg.value)) / store_e) == (address(this).balance - msg.value)) {
                                    if (!store_f == 0) {
                                        if (store_f) {
                                            if (((store_f * msg.value) / store_f) == msg.value) {
                                                if (!((store_e * (address(this).balance - msg.value)) + (store_f * msg.value)) < (store_e * (address(this).balance - msg.value))) {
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
    
    /// @custom:selector    0x678aae5a
    /// @custom:signature   Unresolved_678aae5a(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_678aae5a(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x419469fe
    /// @custom:signature   Unresolved_419469fe(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_419469fe(uint256 arg0) public view {
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * (address(this).balance)) / store_e) == (address(this).balance)) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * unresolved_e56a9973) / store_e) == unresolved_e56a9973) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * unresolved_e56a9973) + (store_f * arg0)) < (store_e * unresolved_e56a9973)) {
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
    
    /// @custom:selector    0x4bac9d0f
    /// @custom:signature   Unresolved_4bac9d0f(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4bac9d0f(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0xa7a4ab32
    /// @custom:signature   Unresolved_a7a4ab32(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a7a4ab32(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   Unresolved_9ca423b3(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9ca423b3(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_i[var_b] / 0x01);
    }
    
    /// @custom:selector    0x8fb25f82
    /// @custom:signature   Unresolved_8fb25f82() public view
    function Unresolved_8fb25f82() public view {
        require(bytes1(unresolved_e309f318 / 0x01));
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (unresolved_ee60bfd0 < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                    if (!(storage_map_c[var_a] + 0) < storage_map_c[var_a]) {
                        if (!store_e == 0) {
                            if (store_e) {
                                if (((store_e * (address(this).balance)) / store_e) == (address(this).balance)) {
                                    if (!store_e == 0) {
                                        if (store_e) {
                                            if (((store_e * unresolved_e56a9973) / store_e) == unresolved_e56a9973) {
                                                if (!store_f == 0) {
                                                    if (store_f) {
                                                        if (((store_f * (storage_map_c[var_a] + 0)) / store_f) == (storage_map_c[var_a] + 0)) {
                                                            if (!((store_e * unresolved_e56a9973) + (store_f * (storage_map_c[var_a] + 0))) < (store_e * unresolved_e56a9973)) {
                                                                if (storage_map_c[var_a] + 0) {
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
    
    /// @custom:selector    0xc26875a4
    /// @custom:signature   Unresolved_c26875a4(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c26875a4(uint256 arg0) public view {
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * unresolved_e56a9973) / store_e) == unresolved_e56a9973) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * (address(this).balance)) / store_e) == (address(this).balance)) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * (address(this).balance)) + (store_f * arg0)) < (store_e * (address(this).balance))) {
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
}