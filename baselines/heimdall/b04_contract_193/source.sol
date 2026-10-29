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
    bytes32 store_j;
    address public unresolved_0e7c1cb5;
    bytes32 store_a;
    address public unresolved_96d6401d;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_313ce567;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    address public unresolved_8da5cb5b;
    
    event Event_ddf252ad();
    event Event_8be0079c();
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   Unresolved_06fdde03() public view returns (string memory)
    function Unresolved_06fdde03() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                var_c = 0x05;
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
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public pure returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public pure returns (bool) {
        return 0;
    }
    
    /// @custom:selector    0x8b257d3d
    /// @custom:signature   Unresolved_8b257d3d(uint256 arg0, bool arg1, uint256 arg2, uint256 arg3) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_8b257d3d(uint256 arg0, bool arg1, uint256 arg2, uint256 arg3) public returns (bool) {
        address var_i = ecrecover(keccak256(var_e), bytes1(arg1), arg2, arg3);
        require(var_i);
        address var_j = address(var_k);
        return !(!bytes1(storage_map_c[var_j]));
    }
    
    /// @custom:selector    0x74f1d6ce
    /// @custom:signature   Unresolved_74f1d6ce(address arg0, address arg1, uint256 arg2) public pure returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_74f1d6ce(address arg0, address arg1, uint256 arg2) public pure returns (uint256) {
        return keccak256(var_d);
    }
    
    /// @custom:selector    0x9a0d6247
    /// @custom:signature   Unresolved_9a0d6247(bool arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public returns (bool)
    /// @param              arg0 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    function Unresolved_9a0d6247(bool arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg3);
        var_a = msg.sender;
        require(!block.timestamp > storage_map_d[var_a]);
        require(arg4 > block.number);
        address var_m = ecrecover(keccak256(var_g), bytes1(arg0), arg1, arg2);
        require(var_m);
        var_a = address(var_n);
        require(bytes1(storage_map_d[var_a]));
        var_a = msg.sender;
        require(!arg3 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg3;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg3);
        return 0x01;
        var_a = msg.sender;
        require(!arg3 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg3;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg3);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public {
        if (msg.sender == (address(unresolved_96d6401d))) {
            address var_a = address(arg1);
            if (!(arg2 + storage_map_d[var_a]) < storage_map_d[var_a]) {
                var_a = address(arg1);
                storage_map_d[var_a] = arg2 + storage_map_d[var_a];
                var_a = address(arg0);
                if (!arg2 > storage_map_d[var_a]) {
                    var_a = address(arg0);
                    storage_map_d[var_a] = storage_map_d[var_a] - arg2;
                    emit Event_ddf252ad(address(arg0), address(arg1), arg2);
                }
            }
        }
    }
    
    /// @custom:selector    0xe2bbb158
    /// @custom:signature   Unresolved_e2bbb158(uint256 arg0, uint256 arg1) public payable returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e2bbb158(uint256 arg0, uint256 arg1) public payable returns (bool) {
        require(!arg1 < 0x01);
        address var_a = msg.sender;
        require(!((arg1 * 0x0e10) + block.timestamp) < storage_map_d[var_a]);
        var_a = msg.sender;
        require(!(msg.value + storage_map_d[var_a]) < storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = msg.value + storage_map_d[var_a];
        storage_map_d[var_a] = (arg1 * 0x0e10) + block.timestamp;
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xd9ee369a
    /// @custom:signature   Unresolved_d9ee369a(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d9ee369a(address arg0, uint256 arg1) public returns (bool) {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length > 0);
        require(!arg1);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        return 0x01;
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return 0x01;
    }
    
    /// @custom:selector    0xeb12d61e
    /// @custom:signature   Unresolved_eb12d61e(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_eb12d61e(address arg0) public {
        address var_a = msg.sender;
        require(bytes1(storage_map_d[var_a]));
        var_a = address(arg0);
        storage_map_d[var_a] = 0x01 | (uint248(storage_map_d[var_a]));
    }
    
    /// @custom:selector    0xcc891023
    /// @custom:signature   Unresolved_cc891023(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_cc891023(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   Unresolved_95d89b41() public view returns (string memory)
    function Unresolved_95d89b41() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_j)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j)))) / 0x02) {
            if (0x1f < (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02)) {
                var_c = 0x06;
                if ((var_a + 0x20) + (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        if (!(address(unresolved_96d6401d)) == (address(arg1))) {
            return 0;
            return 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
}