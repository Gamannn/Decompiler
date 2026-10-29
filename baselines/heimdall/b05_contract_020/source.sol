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
    uint256 public unresolved_6e66f6e9;
    address public unresolved_8da5cb5b;
    bool public unresolved_313ce567;
    uint256 public unresolved_5f77ace0;
    bytes32 store_k;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 store_a;
    mapping(bytes32 => bytes32) storage_map_m;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 store_l;
    uint256 public unresolved_44559f80;
    string public unresolved_95d89b41;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_73124ced;
    
    event Event_2f7f2e67();
    event Event_1ebc8e98();
    event Event_7810746e();
    event Event_f5d4a981();
    event Event_76cb7048();
    event Event_ddf252ad();
    event Event_59ac404e();
    event Event_3de02f82();
    event Event_eee0da36();
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   Unresolved_06fdde03() public view returns (string memory)
    function Unresolved_06fdde03() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                uint256 var_c = 0;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        require(!unresolved_73124ced);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_e[var_a]);
        var_a = address(arg0);
        require(!(storage_map_e[var_a] + arg1) < storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - arg1;
        var_a = address(arg0);
        storage_map_e[var_a] = arg1 + storage_map_e[var_a];
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0x7f81f0b9
    /// @custom:signature   Unresolved_7f81f0b9(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7f81f0b9(uint256 arg0) public returns (bool) {
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            unresolved_73124ced = arg0;
            return 0x01;
        }
    }
    
    /// @custom:selector    0xf3200a1c
    /// @custom:signature   Unresolved_f3200a1c(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f3200a1c(uint256 arg0) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            var_d = 0x01;
            if (0x1f < var_a.length) {
                unresolved_95d89b41 = var_d + (var_a.length + var_a.length);
                if (!var_a.length) {
                    if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_95d89b41)) - 0x01) & (unresolved_95d89b41) / 0x02)) / 0x20)) > keccak256(var_d)) {
                            if (!(unresolved_95d89b41 & (((!unresolved_95d89b41) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
                                if (0x1f < (unresolved_95d89b41 & (((!unresolved_95d89b41) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                                    var_d = 0x01;
                                    if ((var_a + 0x40) + (unresolved_95d89b41 & (((!unresolved_95d89b41) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x40))) {
                                        emit Event_f5d4a981(0x20, (unresolved_95d89b41 & (((!bytes1(unresolved_95d89b41)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit Event_f5d4a981(0x01, (unresolved_95d89b41 & (((!bytes1(unresolved_95d89b41)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (unresolved_95d89b41 / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit Event_f5d4a981(0x01, (unresolved_95d89b41 & (((!bytes1(unresolved_95d89b41)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xbfcc4ab2
    /// @custom:signature   Unresolved_bfcc4ab2(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_bfcc4ab2(uint256 arg0, uint256 arg1) public returns (bool) {
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            unresolved_44559f80 = arg0;
            unresolved_5f77ace0 = arg1;
            emit Event_1ebc8e98(arg0, arg1);
            return 0x01;
        }
    }
    
    /// @custom:selector    0xddb792a0
    /// @custom:signature   Unresolved_ddb792a0(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_ddb792a0(address arg0, address arg1, uint256 arg2) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(arg0);
        require(!(arg2 * store_k) > storage_map_e[var_a]);
        var_a = address(arg1);
        require(!(storage_map_e[var_a] + (arg2 * store_k)) < storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = storage_map_e[var_a] - (arg2 * store_k);
        var_a = address(arg1);
        storage_map_e[var_a] = storage_map_e[var_a] + (arg2 * store_k);
        emit Event_ddf252ad(address(arg0), address(arg1), arg2 * store_k);
    }
    
    /// @custom:selector    0x44708f7d
    /// @custom:signature   Unresolved_44708f7d(uint256 arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_44708f7d(uint256 arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg2  + 0x1f) / 0x20)));
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            unresolved_44559f80 = arg0;
            unresolved_5f77ace0 = arg1;
            var_d = 0x07;
            if (0x1f < var_a.length) {
                store_l = 0x01 + (var_a.length + var_a.length);
                if (!var_a.length) {
                    if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!store_l)) - 0x01) & (store_l) / 0x02)) / 0x20)) > keccak256(var_d)) {
                            emit Event_1ebc8e98(unresolved_44559f80, unresolved_5f77ace0);
                            if (!(store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
                                if (0x1f < (store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                                    var_d = 0x07;
                                    if ((var_a + 0x40) + (store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x40))) {
                                        emit Event_7810746e(0x20, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit Event_7810746e(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (store_l / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit Event_7810746e(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x200d2ed2
    /// @custom:signature   Unresolved_200d2ed2() public view returns (bytes memory)
    function Unresolved_200d2ed2() public view returns (bytes memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_l & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_l)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_l & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_l)))) / 0x02) {
            if (0x1f < (store_l & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_l))) / 0x02)) {
                var_c = 0x07;
                if ((var_a + 0x20) + (store_l & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_l))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0xaf862b6a
    /// @custom:signature   Unresolved_af862b6a(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_af862b6a(uint256 arg0) public returns (bool) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(arg0);
        return 0x01;
    }
    
    /// @custom:selector    0xe349cb12
    /// @custom:signature   Unresolved_e349cb12(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e349cb12(uint256 arg0) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            uint256 var_d = 0;
            if (0x1f < var_a.length) {
                store_a = 0x01 + (var_a.length + var_a.length);
                if (!var_a.length) {
                    if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!store_a)) - 0x01) & (store_a) / 0x02)) / 0x20)) > keccak256(var_d)) {
                            if (!(store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
                                if (0x1f < (store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                                    var_d = 0;
                                    if ((var_a + 0x40) + (store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x40))) {
                                        emit Event_76cb7048(0x20, (store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit Event_76cb7048(0x01, (store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (store_a / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit Event_76cb7048(0x01, (store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x253c8bd4
    /// @custom:signature   Unresolved_253c8bd4(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_253c8bd4(address arg0) public returns (bool) {
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
            emit Event_2f7f2e67(0x20, 0x0c, 0x4f776e65725f6368616e67650000000000000000000000000000000000000000);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x6c237c1c
    /// @custom:signature   Unresolved_6c237c1c(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6c237c1c(uint256 arg0) public returns (bool) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!(arg0 * store_k) > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - (arg0 * store_k);
        unresolved_18160ddd = unresolved_18160ddd - (arg0 * store_k);
        emit Event_3de02f82(address(msg.sender), arg0 * store_k);
        return 0x01;
    }
    
    /// @custom:selector    0xe4c82881
    /// @custom:signature   Unresolved_e4c82881(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4c82881(uint256 arg0) public returns (bool) {
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            unresolved_6e66f6e9 = arg0;
            emit Event_59ac404e(arg0);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x70c7e230
    /// @custom:signature   Unresolved_70c7e230(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_70c7e230(uint256 arg0) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        if (address(unresolved_8da5cb5b) == (address(msg.sender))) {
            var_d = 0x07;
            if (0x1f < var_a.length) {
                store_l = 0x01 + (var_a.length + var_a.length);
                if (!var_a.length) {
                    if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!store_l)) - 0x01) & (store_l) / 0x02)) / 0x20)) > keccak256(var_d)) {
                            if (!(store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
                                if (0x1f < (store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                                    var_d = 0x07;
                                    if ((var_a + 0x40) + (store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x40))) {
                                        emit Event_7810746e(0x20, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit Event_7810746e(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (store_l / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit Event_7810746e(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x0f822b78
    /// @custom:signature   Unresolved_0f822b78(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_0f822b78(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!(arg1 * store_k) > storage_map_e[var_a]);
        var_a = address(arg0);
        require(!(storage_map_e[var_a] + (arg1 * store_k)) < storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - (arg1 * store_k);
        var_a = address(arg0);
        storage_map_e[var_a] = (arg1 * store_k) + storage_map_e[var_a];
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1 * store_k);
    }
    
    /// @custom:selector    0xe8c7df8a
    /// @custom:signature   Unresolved_e8c7df8a(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e8c7df8a(uint256 arg0) public returns (bool) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!(arg0 * store_k) > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] + (arg0 * store_k);
        unresolved_18160ddd = (arg0 * store_k) + unresolved_18160ddd;
        emit Event_eee0da36(address(msg.sender), arg0 * store_k);
        return 0x01;
    }
}