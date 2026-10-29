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
    string public constant unresolved_06fdde03 = "FIREDATE";
    uint256 public constant unresolved_313ce567 = 0;
    string public constant unresolved_95d89b41 = "LIPS";
    uint256 public constant unresolved_6f7920fd = 88000000000000000000000000;
    
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public unresolved_91b43d13;
    address public unresolved_9a0750d5;
    uint256 public unresolved_d648a647;
    uint256 public unresolved_d6f3c45f;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_cdcb3cdb;
    uint256 public unresolved_4172d080;
    mapping(bytes32 => bytes32) storage_map_k;
    address public unresolved_a81c3bdf;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        if (arg1 > storage_map_a[var_a]) {
            if (arg1 > storage_map_a[var_a]) {
                return 0;
                var_a = msg.sender;
                storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                var_a = address(arg0);
                storage_map_a[var_a] = arg1 + storage_map_a[var_a];
                emit Event_ddf252ad(msg.sender, address(arg0), arg1);
                return 0x01;
                if (!arg1 > 0) {
                    var_a = msg.sender;
                    storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                    var_a = address(arg0);
                    storage_map_a[var_a] = arg1 + storage_map_a[var_a];
                    emit Event_ddf252ad(msg.sender, address(arg0), arg1);
                    return 0x01;
                    return 0;
                }
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        if (arg2 > storage_map_a[var_a]) {
            if (arg2 > storage_map_a[var_a]) {
                if (arg2 > storage_map_a[var_a]) {
                    return 0;
                    var_a = address(arg1);
                    storage_map_a[var_a] = arg2 + storage_map_a[var_a];
                    var_a = address(arg0);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    var_a = msg.sender;
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    emit Event_ddf252ad(address(arg0), address(arg1), arg2);
                    return 0x01;
                    if (!arg2 > 0) {
                        var_a = address(arg1);
                        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
                        var_a = address(arg0);
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        var_a = msg.sender;
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
                        return 0x01;
                        return 0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xb4427263
    /// @custom:signature   Unresolved_b4427263() public
    function Unresolved_b4427263() public {
        require(!bytes1(unresolved_9a0750d5 / 0x010000000000000000000000000000000000000000));
        require(!block.number < unresolved_d648a647);
        require(block.number < unresolved_91b43d13);
        require(msg.value > 0);
        require(msg.value);
        require(((unresolved_4172d080 * msg.value) / msg.value) == unresolved_4172d080);
        require(((unresolved_4172d080 * msg.value) + unresolved_cdcb3cdb) < unresolved_cdcb3cdb);
        require(!((unresolved_4172d080 * msg.value) + unresolved_cdcb3cdb) < (unresolved_4172d080 * msg.value));
        unresolved_cdcb3cdb = (unresolved_4172d080 * msg.value) + unresolved_cdcb3cdb;
        require(!unresolved_d6f3c45f < ((unresolved_4172d080 * msg.value) + unresolved_cdcb3cdb));
    }
    
    /// @custom:selector    0x05261aea
    /// @custom:signature   Unresolved_05261aea(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_05261aea(uint256 arg0) public {
        require(!bytes1(unresolved_9a0750d5 / 0x010000000000000000000000000000000000000000));
        unresolved_9a0750d5 = 0x010000000000000000000000000000000000000000 | (uint248(unresolved_9a0750d5));
        require(arg0 < address(this).balance);
        (bool success, bytes memory ret0) = address(unresolved_a81c3bdf).transfer(arg0);
    }
    
    /// @custom:selector    0xb0557bf1
    /// @custom:signature   Unresolved_b0557bf1(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_b0557bf1(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        if (block.number < unresolved_d648a647) {
            if (!unresolved_9a0750d5 / 0x010000000000000000000000000000000000000000) {
                unresolved_4172d080 = arg0;
                unresolved_d6f3c45f = arg1;
                unresolved_d648a647 = arg2;
                unresolved_91b43d13 = arg3;
            }
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x50312c9e
    /// @custom:signature   Unresolved_50312c9e() public view returns (uint256)
    function Unresolved_50312c9e() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x54fd4d50
    /// @custom:signature   Unresolved_54fd4d50() public view returns (bytes memory)
    function Unresolved_54fd4d50() public view returns (bytes memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_j)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j)))) / 0x02) {
            if (0x1f < (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02)) {
                var_c = 0x03;
                if ((var_a + 0x20) + (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
}