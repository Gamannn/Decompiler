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
    uint256 public tokenReward;
    address public owner;
    bool public decimals;
    uint256 public stop_token_time;
    bytes32 store_k;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 store_a;
    mapping(bytes32 => bytes32) storage_map_m;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 store_l;
    uint256 public start_token_time;
    string public symbol;
    uint256 public totalSupply;
    uint256 public transferLock;
    
    event change_Owner(string);
    event change_Time_Stamp(uint256, uint256);
    event change_Status(string);
    event change_Symbol(string);
    event change_Name(string);
    event Transfer(address, address, uint256);
    event change_TokenReward(uint256);
    event token_Burn(address, uint256);
    event token_Add(address, uint256);
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   name() public view returns (string memory)
    function name() public view returns (string memory) {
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
    /// @custom:signature   transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public {
        require(!transferLock);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_e[var_a]);
        var_a = address(arg0);
        require(!(storage_map_e[var_a] + arg1) < storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - arg1;
        var_a = address(arg0);
        storage_map_e[var_a] = arg1 + storage_map_e[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0x7f81f0b9
    /// @custom:signature   setTransferLock(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTransferLock(uint256 arg0) public returns (bool) {
        if (address(owner) == (address(msg.sender))) {
            transferLock = arg0;
            return 0x01;
        }
    }
    
    /// @custom:selector    0xf3200a1c
    /// @custom:signature   Unresolved_f3200a1c(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f3200a1c(uint256 arg0) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        if (address(owner) == (address(msg.sender))) {
            var_d = 0x01;
            if (0x1f < var_a.length) {
                symbol = var_d + (var_a.length + var_a.length);
                if (!var_a.length) {
                    if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!symbol)) - 0x01) & (symbol) / 0x02)) / 0x20)) > keccak256(var_d)) {
                            if (!(symbol & (((!symbol) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
                                if (0x1f < (symbol & (((!symbol) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                                    var_d = 0x01;
                                    if ((var_a + 0x40) + (symbol & (((!symbol) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x40))) {
                                        emit change_Symbol(0x20, (symbol & (((!bytes1(symbol)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit change_Symbol(0x01, (symbol & (((!bytes1(symbol)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (symbol / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit change_Symbol(0x01, (symbol & (((!bytes1(symbol)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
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
    /// @custom:signature   change_time_stamp(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function change_time_stamp(uint256 arg0, uint256 arg1) public returns (bool) {
        if (address(owner) == (address(msg.sender))) {
            start_token_time = arg0;
            stop_token_time = arg1;
            emit change_Time_Stamp(arg0, arg1);
            return 0x01;
        }
    }
    
    /// @custom:selector    0xddb792a0
    /// @custom:signature   admin_from_To_transfer(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function admin_from_To_transfer(address arg0, address arg1, uint256 arg2) public {
        require(address(owner) == (address(msg.sender)));
        address var_a = address(arg0);
        require(!(arg2 * store_k) > storage_map_e[var_a]);
        var_a = address(arg1);
        require(!(storage_map_e[var_a] + (arg2 * store_k)) < storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = storage_map_e[var_a] - (arg2 * store_k);
        var_a = address(arg1);
        storage_map_e[var_a] = storage_map_e[var_a] + (arg2 * store_k);
        emit Transfer(address(arg0), address(arg1), arg2 * store_k);
    }
    
    /// @custom:selector    0x44708f7d
    /// @custom:signature   Unresolved_44708f7d(uint256 arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_44708f7d(uint256 arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg2  + 0x1f) / 0x20)));
        if (address(owner) == (address(msg.sender))) {
            start_token_time = arg0;
            stop_token_time = arg1;
            var_d = 0x07;
            if (0x1f < var_a.length) {
                store_l = 0x01 + (var_a.length + var_a.length);
                if (!var_a.length) {
                    if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!store_l)) - 0x01) & (store_l) / 0x02)) / 0x20)) > keccak256(var_d)) {
                            emit change_Time_Stamp(start_token_time, stop_token_time);
                            if (!(store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
                                if (0x1f < (store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                                    var_d = 0x07;
                                    if ((var_a + 0x40) + (store_l & (((!store_l) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x40))) {
                                        emit change_Status(0x20, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit change_Status(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (store_l / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit change_Status(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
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
    /// @custom:signature   status() public view returns (bytes memory)
    function status() public view returns (bytes memory) {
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
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_m[var_b];
    }
    
    /// @custom:selector    0xaf862b6a
    /// @custom:signature   ETH_withdraw(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ETH_withdraw(uint256 arg0) public returns (bool) {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(arg0);
        return 0x01;
    }
    
    /// @custom:selector    0xe349cb12
    /// @custom:signature   Unresolved_e349cb12(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e349cb12(uint256 arg0) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        if (address(owner) == (address(msg.sender))) {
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
                                        emit change_Name(0x20, (store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit change_Name(0x01, (store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (store_a / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit change_Name(0x01, (store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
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
    /// @custom:signature   change_owner(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function change_owner(address arg0) public returns (bool) {
        if (address(owner) == (address(msg.sender))) {
            owner = (address(arg0)) | (uint96(owner));
            emit change_Owner(0x20, 0x0c, 0x4f776e65725f6368616e67650000000000000000000000000000000000000000);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x6c237c1c
    /// @custom:signature   admin_token_burn(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function admin_token_burn(uint256 arg0) public returns (bool) {
        require(address(owner) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!(arg0 * store_k) > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - (arg0 * store_k);
        totalSupply = totalSupply - (arg0 * store_k);
        emit token_Burn(address(msg.sender), arg0 * store_k);
        return 0x01;
    }
    
    /// @custom:selector    0xe4c82881
    /// @custom:signature   change_tokenReward(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function change_tokenReward(uint256 arg0) public returns (bool) {
        if (address(owner) == (address(msg.sender))) {
            tokenReward = arg0;
            emit change_TokenReward(arg0);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x70c7e230
    /// @custom:signature   Unresolved_70c7e230(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_70c7e230(uint256 arg0) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        if (address(owner) == (address(msg.sender))) {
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
                                        emit change_Status(0x20, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
                                        return 0x01;
                                        emit change_Status(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02, (store_l / 0x0100) * 0x0100);
                                        return 0x01;
                                        emit change_Status(0x01, (store_l & (((!bytes1(store_l)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02);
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
    /// @custom:signature   admin_transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function admin_transfer(address arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!(arg1 * store_k) > storage_map_e[var_a]);
        var_a = address(arg0);
        require(!(storage_map_e[var_a] + (arg1 * store_k)) < storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - (arg1 * store_k);
        var_a = address(arg0);
        storage_map_e[var_a] = (arg1 * store_k) + storage_map_e[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1 * store_k);
    }
    
    /// @custom:selector    0xe8c7df8a
    /// @custom:signature   admin_token_add(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function admin_token_add(uint256 arg0) public returns (bool) {
        require(address(owner) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!(arg0 * store_k) > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] + (arg0 * store_k);
        totalSupply = (arg0 * store_k) + totalSupply;
        emit token_Add(address(msg.sender), arg0 * store_k);
        return 0x01;
    }
}