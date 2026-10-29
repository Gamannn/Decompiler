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
    mapping(bytes32 => bytes32) storage_map_h;
    address public unresolved_be10862b;
    mapping(bytes32 => bytes32) storage_map_i;
    mapping(bytes32 => bytes32) storage_map_p;
    mapping(bytes32 => bytes32) storage_map_s;
    address public unresolved_53dad947;
    bytes32 storage_map_h[unresolved_af944fc7 - 0x01];
    address public unresolved_3f479562;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_e;
    address public unresolved_ca75d770;
    uint256 public unresolved_d1ecdec6;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_335b52f2;
    mapping(bytes32 => bytes32) storage_map_m;
    bytes32 store_n;
    mapping(bytes32 => bytes32) storage_map_o;
    mapping(bytes32 => bytes32) storage_map_q;
    address public unresolved_3aaec03d;
    uint256 public unresolved_af944fc7;
    
    event Event_9326a8f0();
    
    /// @custom:selector    0xa16d5960
    /// @custom:signature   Unresolved_a16d5960(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a16d5960(address arg0) public {
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_b[var_a] / 0x01));
        unresolved_be10862b = (address(arg0) * 0x01) | (uint96(unresolved_be10862b));
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
        unresolved_be10862b = (address(arg0) * 0x01) | (uint96(unresolved_be10862b));
    }
    
    /// @custom:selector    0xddf0b009
    /// @custom:signature   Unresolved_ddf0b009(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ddf0b009(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_af944fc7) {
            var_a = 0x0b;
            return address(storage_map_e[var_a] / 0x01);
        }
    }
    
    /// @custom:selector    0x1698c7ff
    /// @custom:signature   Unresolved_1698c7ff(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1698c7ff(address arg0) public {
        require(address(msg.sender) == (address(unresolved_53dad947 / 0x01)));
        address var_a = address(arg0);
        if (!unresolved_af944fc7 > storage_map_b[var_a]) {
            var_a = address(arg0);
            if (storage_map_b[var_a] < unresolved_af944fc7) {
                var_a = 0x0b;
                if (!(address(storage_map_g[var_a] / 0x01)) == (address(arg0))) {
                    if ((unresolved_af944fc7 - 0x01) < unresolved_af944fc7) {
                        var_a = address(arg0);
                        if (storage_map_b[var_a] < unresolved_af944fc7) {
                            var_a = 0x0b;
                            storage_map_g[var_a] = (address(storage_map_h[unresolved_af944fc7 - 0x01] / 0x01) * 0x01) | (uint96(storage_map_g[var_a]));
                            if ((unresolved_af944fc7 - 0x01) < unresolved_af944fc7) {
                                var_a = address(storage_map_h[unresolved_af944fc7 - 0x01] / 0x01);
                                storage_map_b[var_a] = storage_map_b[var_a];
                                var_a = address(arg0);
                                storage_map_b[var_a] = 0x09184e729fff;
                                if ((unresolved_af944fc7 - 0x01) < unresolved_af944fc7) {
                                    storage_map_h[unresolved_af944fc7 - 0x01] = uint96(storage_map_h[unresolved_af944fc7 - 0x01]);
                                    unresolved_af944fc7 = unresolved_af944fc7 - 0x01;
                                    if (!unresolved_af944fc7 > (unresolved_af944fc7 - 0x01)) {
                                        var_a = 0x0b;
                                        if (!(keccak256(var_a) + unresolved_af944fc7) > (keccak256(var_a) + (unresolved_af944fc7 - 0x01))) {
                                            storage_map_i[var_a] = 0;
                                            if (!(keccak256(var_a) + unresolved_af944fc7) > (0x01 + (keccak256(var_a) + (unresolved_af944fc7 - 0x01)))) {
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
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
        require(!(address(msg.sender)) == (address(unresolved_be10862b / 0x01)));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < block.timestamp);
        require(!storage_map_b[var_a] < block.timestamp);
        return 0;
        var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        var_a = address(msg.sender);
        require(!storage_map_b[var_a] < 0x2386f26fc10000);
        require(!arg0 == 0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
        return 0x01;
        var_a = address(msg.sender);
        if (!unresolved_af944fc7 > storage_map_b[var_a]) {
            var_a = address(msg.sender);
            if (storage_map_b[var_a] < unresolved_af944fc7) {
                var_a = 0x0b;
                if (!(address(storage_map_g[var_a] / 0x01)) == (address(msg.sender))) {
                    if ((unresolved_af944fc7 - 0x01) < unresolved_af944fc7) {
                        var_a = address(msg.sender);
                        if (storage_map_b[var_a] < unresolved_af944fc7) {
                            var_a = 0x0b;
                            storage_map_g[var_a] = (address(storage_map_h[unresolved_af944fc7 - 0x01] / 0x01) * 0x01) | (uint96(storage_map_g[var_a]));
                            if ((unresolved_af944fc7 - 0x01) < unresolved_af944fc7) {
                                var_a = address(storage_map_h[unresolved_af944fc7 - 0x01] / 0x01);
                                storage_map_b[var_a] = storage_map_b[var_a];
                                var_a = address(msg.sender);
                                storage_map_b[var_a] = 0x09184e729fff;
                                if ((unresolved_af944fc7 - 0x01) < unresolved_af944fc7) {
                                    storage_map_h[unresolved_af944fc7 - 0x01] = uint96(storage_map_h[unresolved_af944fc7 - 0x01]);
                                    unresolved_af944fc7 = unresolved_af944fc7 - 0x01;
                                    if (!unresolved_af944fc7 > (unresolved_af944fc7 - 0x01)) {
                                        var_a = 0x0b;
                                        if (!(keccak256(var_a) + unresolved_af944fc7) > (keccak256(var_a) + (unresolved_af944fc7 - 0x01))) {
                                            storage_map_i[var_a] = 0;
                                            if (!(keccak256(var_a) + unresolved_af944fc7) > (0x01 + (keccak256(var_a) + (unresolved_af944fc7 - 0x01)))) {
                                            }
                                            if (0x04) {
                                                if (!(unresolved_d1ecdec6 / 0x04) > unresolved_d1ecdec6) {
                                                    if (!(unresolved_d1ecdec6 - (unresolved_d1ecdec6 / 0x04)) == 0) {
                                                        if (unresolved_d1ecdec6 - (unresolved_d1ecdec6 / 0x04)) {
                                                            if (((unresolved_d1ecdec6 - (unresolved_d1ecdec6 / 0x04)) * 0x0f) / (unresolved_d1ecdec6 - (unresolved_d1ecdec6 / 0x04)) == 0x0f) {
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
    
    /// @custom:selector    0xe5726b7f
    /// @custom:signature   Unresolved_e5726b7f(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e5726b7f(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_b[var_a] / 0x01));
        require(!(address(msg.sender)) == (address(arg0)));
        var_a = address(arg0);
        storage_map_b[var_a] = (arg1 * 0x01) | (uint248(storage_map_b[var_a]));
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
    }
    
    /// @custom:selector    0xe5919a4f
    /// @custom:signature   Unresolved_e5919a4f(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e5919a4f(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_m[var_b] / 0x01));
    }
    
    /// @custom:selector    0x14db8c7d
    /// @custom:signature   Unresolved_14db8c7d(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_14db8c7d(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x59e0cf23
    /// @custom:signature   Unresolved_59e0cf23(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_59e0cf23(address arg0) public {
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_b[var_a] / 0x01));
        require(!bytes1(store_n / 0x01));
        unresolved_53dad947 = (address(arg0) * 0x01) | (uint96(unresolved_53dad947));
        store_n = (0x01 * 0x01) | (uint248(store_n));
        require(address(msg.sender) == (address(unresolved_ca75d770 / 0x01)));
    }
    
    /// @custom:selector    0xaad13b15
    /// @custom:signature   Unresolved_aad13b15(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_aad13b15(address arg0, uint256 arg1) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg1)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(address(msg.sender) == (address(unresolved_53dad947 / 0x01)));
        require(!unresolved_af944fc7 == 0);
        require(var_a.length < 0x20);
        require((var_a.length - 0x20) < 0x20);
        require(unresolved_af944fc7);
        require(var_a.length < 0x20);
        require((var_a.length - 0x20) < 0x20);
        require(0x03e8);
        require(((keccak256(var_h) / 0x01) % unresolved_af944fc7) < unresolved_af944fc7);
        address var_i = address(arg0);
        require(storage_map_o[var_i] < 0x2386f26fc10000);
        require(!(address(arg0)) == (address(storage_map_p[(keccak256(var_h) / 0x01) % unresolved_af944fc7] / 0x01)));
        var_i = address(storage_map_p[(keccak256(var_h) / 0x01) % unresolved_af944fc7] / 0x01);
        require(!(storage_map_o[var_i] + storage_map_o[var_i]) < storage_map_o[var_i]);
        require(storage_map_o[var_i] + storage_map_o[var_i]);
        require((storage_map_o[var_i] * 0x03e8) / (storage_map_o[var_i] + storage_map_o[var_i]) > 0x03be);
        var_i = address(arg0);
        emit Event_9326a8f0(address(arg0), address(storage_map_p[(keccak256(var_h) / 0x01) % unresolved_af944fc7] / 0x01), (keccak256(var_h) / 0x01) % 0x03e8, storage_map_o[var_i] + storage_map_o[var_i], storage_map_o[var_i]);
        require(((keccak256(var_h) / 0x01) % 0x03e8) > 0x03e6);
        var_i = address(arg0);
        require(!storage_map_o[var_i] == 0);
        require(storage_map_o[var_i]);
        require((storage_map_o[var_i] * 0x05) / storage_map_o[var_i] == 0x05);
        require(0x64);
        var_i = address(arg0);
        require(!((storage_map_o[var_i] * 0x05) / 0x64) > storage_map_o[var_i]);
        var_i = address(storage_map_p[(keccak256(var_h) / 0x01) % unresolved_af944fc7] / 0x01);
        require(!storage_map_o[var_i] == 0);
        require(storage_map_o[var_i]);
        require((storage_map_o[var_i] * 0x05) / storage_map_o[var_i] == 0x05);
        require(0x64);
        var_i = address(storage_map_p[(keccak256(var_h) / 0x01) % unresolved_af944fc7] / 0x01);
        require(!((storage_map_o[var_i] * 0x05) / 0x64) > storage_map_o[var_i]);
        var_i = address(arg0);
        storage_map_o[var_i] = block.timestamp + 0x015180;
        unresolved_af944fc7 = 0x01 + unresolved_af944fc7;
        if (!unresolved_af944fc7 > (0x01 + unresolved_af944fc7)) {
            var_i = 0x0b;
            storage_map_q[var_i] = (address(arg0) * 0x01) | (uint96(storage_map_q[var_i]));
            var_i = address(arg0);
            storage_map_o[var_i] = unresolved_af944fc7 - 0x01;
            unresolved_3aaec03d = (address(arg0) * 0x01) | (uint96(unresolved_3aaec03d));
            var_i = 0x0b;
            if (!(keccak256(var_i) + unresolved_af944fc7) > (keccak256(var_i) + (0x01 + unresolved_af944fc7))) {
                var_i = 0x0b;
                storage_map_q[var_i] = (address(arg0) * 0x01) | (uint96(storage_map_q[var_i]));
                var_i = address(arg0);
                storage_map_o[var_i] = unresolved_af944fc7 - 0x01;
                unresolved_3aaec03d = (address(arg0) * 0x01) | (uint96(unresolved_3aaec03d));
            }
        }
    }
    
    /// @custom:selector    0x329d47c3
    /// @custom:signature   Unresolved_329d47c3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_329d47c3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0x9bf08a06
    /// @custom:signature   Unresolved_9bf08a06() public payable returns (bool)
    function Unresolved_9bf08a06() public payable returns (bool) {
        require(msg.value < 0x2386f26fc10000);
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] == 0x09184e729fff);
        var_a = address(msg.sender);
        if (!unresolved_af944fc7 > storage_map_b[var_a]) {
            var_a = address(msg.sender);
            storage_map_b[var_a] = block.timestamp + 0x015180;
            unresolved_af944fc7 = 0x01 + unresolved_af944fc7;
            if (!unresolved_af944fc7 > (0x01 + unresolved_af944fc7)) {
                var_a = 0x0b;
                storage_map_s[var_a] = (address(msg.sender) * 0x01) | (uint96(storage_map_s[var_a]));
                var_a = address(msg.sender);
                storage_map_b[var_a] = unresolved_af944fc7 - 0x01;
                var_a = address(msg.sender);
                storage_map_b[var_a] = storage_map_b[var_a] + msg.value;
                var_a = address(msg.sender);
                require(!unresolved_af944fc7 > storage_map_b[var_a]);
                require(!unresolved_af944fc7 > (0x01 + unresolved_af944fc7));
                unresolved_3f479562 = (address(msg.sender) * 0x01) | (uint96(unresolved_3f479562));
                return 0x01;
                return 0x01;
                var_a = 0x0b;
                require(!storage_map_b[var_a] > storage_map_b[var_a]);
            }
            require(!block.timestamp < unresolved_335b52f2);
            var_a = 0x0b;
            require(storage_map_b[var_a] < unresolved_af944fc7);
        }
        require(!msg.value < 0x2386f26fc10000);
    }
    
    /// @custom:selector    0xc5cd2602
    /// @custom:signature   Unresolved_c5cd2602(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c5cd2602(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0xd2c9ed27
    /// @custom:signature   Unresolved_d2c9ed27(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d2c9ed27(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0xe74a5847
    /// @custom:signature   Unresolved_e74a5847(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e74a5847(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
}