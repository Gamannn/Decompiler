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
    uint256 public constant unresolved_78e7e5ea = 251873783750765705780107537465947399526868561248;
    uint256 public constant unresolved_a99ce372 = 1000;
    uint256 public constant unresolved_f6b9fd79 = 300;
    uint256 public constant unresolved_33d97457 = 86400;
    
    uint256 public unresolved_b95a8327;
    address public unresolved_389cabee;
    bool public unresolved_158ef93e;
    uint256 public unresolved_84691cd8;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public unresolved_88865347;
    
    
    /// @custom:selector    0x3b653755
    /// @custom:signature   Unresolved_3b653755(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3b653755(uint256 arg0) public payable {
        require(!unresolved_b95a8327);
        unresolved_158ef93e = 0x01 | (uint248(unresolved_158ef93e));
        unresolved_b95a8327 = arg0;
    }
    
    /// @custom:selector    0x5f7d35a9
    /// @custom:signature   Unresolved_5f7d35a9(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_5f7d35a9(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xc453cdd4
    /// @custom:signature   Unresolved_c453cdd4() public view returns (uint256)
    function Unresolved_c453cdd4() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xdd7db870
    /// @custom:signature   Unresolved_dd7db870(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd7db870(address arg0) public {
        require(bytes1(unresolved_158ef93e));
        require(address(unresolved_158ef93e / 0x0100) == (address(msg.sender)));
        address var_a = address(arg0);
        require(!storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = block.timestamp;
        storage_map_d[var_a] = 0x012c;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x03e8;
    }
    
    /// @custom:selector    0x0b86deb9
    /// @custom:signature   Unresolved_0b86deb9(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0b86deb9(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xbf3b1101
    /// @custom:signature   Unresolved_bf3b1101(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_bf3b1101(address arg0) public {
        require(address(unresolved_158ef93e / 0x0100) == (address(msg.sender)));
        require(address(arg0));
        unresolved_389cabee = (address(arg0)) | (uint96(unresolved_389cabee));
    }
    
    /// @custom:selector    0x3fdb372a
    /// @custom:signature   Unresolved_3fdb372a() public view
    function Unresolved_3fdb372a() public view {
        require(bytes1(unresolved_158ef93e));
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] > storage_map_d[var_a]);
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x463c3347
    /// @custom:signature   Unresolved_463c3347() public view returns (uint256)
    function Unresolved_463c3347() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xd1df8b5a
    /// @custom:signature   Unresolved_d1df8b5a(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d1df8b5a(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x8700522a
    /// @custom:signature   Unresolved_8700522a(uint256 arg0, address arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8700522a(uint256 arg0, address arg1) public {
        require(address(unresolved_158ef93e / 0x0100) == (address(msg.sender)));
        uint256 var_a = 0;
        uint256 var_c = arg0;
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_af259886(var_c, var_d); // call
        var_a = 0;
        var_c = arg0;
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_d73478f8(var_c, var_d); // call
        require(var_e.length);
        var_a = 0;
        var_c = arg0;
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_476d7c13(var_c, var_d); // call
        if (var_e.length) {
            if (!0 < 0) {
                if (var_e.length) {
                    if (((0x09 * var_e.length) / var_e.length) == 0x09) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x229824c4
    /// @custom:signature   Unresolved_229824c4(uint256 arg0, uint256 arg1, uint256 arg2) public pure
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_229824c4(uint256 arg0, uint256 arg1, uint256 arg2) public pure {
        if (arg2) {
            if (arg2) {
                if (((0x2710 * arg2) / arg2) == 0x2710) {
                    if (arg1) {
                        if (arg1) {
                            if (((0x2710 * arg1) / arg1) == 0x2710) {
                                if (arg0) {
                                    if (arg0) {
                                        if (((0x1388 * arg0) / arg0) == 0x1388) {
                                            if (!((0x1388 * arg0) + (0x2710 * arg1)) < (0x2710 * arg1)) {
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
    
    /// @custom:selector    0xeab9eb2d
    /// @custom:signature   Unresolved_eab9eb2d() public view
    function Unresolved_eab9eb2d() public view {
        require(bytes1(unresolved_158ef93e));
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x049948b0
    /// @custom:signature   Unresolved_049948b0() public view
    function Unresolved_049948b0() public view {
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x3632803f
    /// @custom:signature   Unresolved_3632803f(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3632803f(uint256 arg0) public view {
        if (address(this).balance) {
            if (unresolved_b95a8327) {
                if (unresolved_b95a8327) {
                    if (((0x2710 * unresolved_b95a8327) / unresolved_b95a8327) == 0x2710) {
                        if (arg0) {
                            if (arg0) {
                                if (((0x1388 * arg0) / arg0) == 0x1388) {
                                    if (!((0x1388 * arg0) + (0x2710 * unresolved_b95a8327)) < (0x2710 * unresolved_b95a8327)) {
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
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   Unresolved_9ca423b3(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9ca423b3(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_c[var_b]);
    }
    
    /// @custom:selector    0xbfaabb84
    /// @custom:signature   Unresolved_bfaabb84(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_bfaabb84(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xc12c202c
    /// @custom:signature   Unresolved_c12c202c(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c12c202c(address arg0) public view {
        address var_a = address(arg0);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(arg0);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6e4df96e
    /// @custom:signature   Unresolved_6e4df96e() public view
    function Unresolved_6e4df96e() public view {
        require(bytes1(unresolved_158ef93e));
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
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
                if (((0x03 * arg0) / arg0) == 0x03) {
                    if (0x64) {
                        return (0x03 * arg0) / 0x64;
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
    
    /// @custom:selector    0xeeca6df7
    /// @custom:signature   Unresolved_eeca6df7() public
    function Unresolved_eeca6df7() public {
        require(bytes1(unresolved_158ef93e));
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = block.timestamp;
        storage_map_d[var_a] = 0x012c;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x03e8;
    }
    
    /// @custom:selector    0x0c0e5f0d
    /// @custom:signature   Unresolved_0c0e5f0d(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_0c0e5f0d(uint256 arg0, uint256 arg1) public view {
        if (unresolved_b95a8327) {
            if (unresolved_b95a8327) {
                if (((0x2710 * unresolved_b95a8327) / unresolved_b95a8327) == 0x2710) {
                    if (arg1) {
                        if (arg1) {
                            if (((0x2710 * arg1) / arg1) == 0x2710) {
                                if (arg0) {
                                    if (arg0) {
                                        if (((0x1388 * arg0) / arg0) == 0x1388) {
                                            if (!((0x1388 * arg0) + (0x2710 * arg1)) < (0x2710 * arg1)) {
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
    
    /// @custom:selector    0x8ba8ffc6
    /// @custom:signature   Unresolved_8ba8ffc6() public view
    function Unresolved_8ba8ffc6() public view {
        require(bytes1(unresolved_158ef93e));
        require(!msg.value > (address(this).balance));
        require(!msg.value > (address(this).balance - msg.value));
        if (!msg.value > (address(this).balance)) {
            if (unresolved_b95a8327) {
                if (unresolved_b95a8327) {
                    if (((0x2710 * unresolved_b95a8327) / unresolved_b95a8327) == 0x2710) {
                        if (address(this).balance - msg.value) {
                            if (msg.value) {
                                if (msg.value) {
                                    if (((0x1388 * msg.value) / msg.value) == 0x1388) {
                                        if (!((0x1388 * msg.value) + 0) < 0) {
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
    
    /// @custom:selector    0x2011f8db
    /// @custom:signature   Unresolved_2011f8db(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2011f8db(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x868a8813
    /// @custom:signature   Unresolved_868a8813(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_868a8813(uint256 arg0) public view {
        if (unresolved_b95a8327) {
            if (unresolved_b95a8327) {
                if (((0x2710 * unresolved_b95a8327) / unresolved_b95a8327) == 0x2710) {
                    if (address(this).balance) {
                        if (arg0) {
                            if (arg0) {
                                if (((0x1388 * arg0) / arg0) == 0x1388) {
                                    if (!((0x1388 * arg0) + 0) < 0) {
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
    
    /// @custom:selector    0x2009a059
    /// @custom:signature   Unresolved_2009a059(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2009a059(address arg0) public {
        uint256 var_a = 0;
        address var_c = address(arg0);
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_073b3bf9(var_c, var_d); // call
        var_a = 0;
        var_c = address(arg0);
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_caaa2045(var_c, var_d); // call
        require(var_e.length);
        var_a = 0;
        var_c = address(arg0);
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_0fd56202(var_c, var_d); // call
        if (var_e.length) {
            if (!0 < 0) {
                if (var_e.length) {
                    if (((0x09 * var_e.length) / var_e.length) == 0x09) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x98e3d1d3
    /// @custom:signature   Unresolved_98e3d1d3() public view returns (uint256)
    function Unresolved_98e3d1d3() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xff727258
    /// @custom:signature   Unresolved_ff727258(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_ff727258(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x0e5c011e
    /// @custom:signature   Unresolved_0e5c011e(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0e5c011e(address arg0) public view {
        require(bytes1(unresolved_158ef93e));
        address var_a = address(msg.sender);
        if (address(storage_map_d[var_a])) {
            if (address(storage_map_d[var_a])) {
                var_a = address(msg.sender);
                if (!storage_map_d[var_a] > block.timestamp) {
                    var_a = address(msg.sender);
                    if (!0x01 > storage_map_d[var_a]) {
                        if (0x05) {
                            if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                                if (storage_map_d[var_a]) {
                                    if (storage_map_d[var_a]) {
                                        if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                            var_a = address(msg.sender);
                                            if (address(storage_map_d[var_a]) == (address(msg.sender))) {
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
    
    /// @custom:selector    0x486b9f88
    /// @custom:signature   Unresolved_486b9f88(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_486b9f88(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xb085a5af
    /// @custom:signature   Unresolved_b085a5af() public view returns (uint256)
    function Unresolved_b085a5af() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
}