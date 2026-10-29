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
    bytes32 store_a;
    bytes32 store_e;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public unresolved_313ce567;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_c;
    address store_f;
    bytes32 store_d;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   Unresolved_06fdde03() public view returns (string memory)
    function Unresolved_06fdde03() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                var_c = 0x04;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x2c4e722e
    /// @custom:signature   Unresolved_2c4e722e() public view returns (uint256)
    function Unresolved_2c4e722e() public view returns (uint256) {
        return block.number;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        require(arg1 > storage_map_c[var_a]);
        require(arg1 > storage_map_c[var_a]);
        require(!arg1 > storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = arg1 + storage_map_c[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
        var_a = address(arg0);
        require((storage_map_c[var_a] + arg1) > storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = arg1 + storage_map_c[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
        if (!arg1 > 0) {
        }
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   Unresolved_95d89b41() public view returns (string memory)
    function Unresolved_95d89b41() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_d & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_d)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_d & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_d)))) / 0x02) {
            if (0x1f < (store_d & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_d))) / 0x02)) {
                var_c = 0x03;
                if ((var_a + 0x20) + (store_d & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_d))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(msg.sender == (address(store_e)));
        store_f = (address(arg0)) | (uint96(store_f));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   Unresolved_79ba5097() public
    function Unresolved_79ba5097() public {
        if (!msg.sender == (address(store_f))) {
            store_e = (address(store_f)) | (uint96(store_e));
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(arg2 > storage_map_c[var_a]);
        require(arg2 > storage_map_c[var_a]);
        require(arg2 > storage_map_c[var_a]);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(arg1);
        storage_map_c[var_a] = arg2 + storage_map_c[var_a];
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
        var_a = address(arg1);
        require((storage_map_c[var_a] + arg2) > storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(arg1);
        storage_map_c[var_a] = arg2 + storage_map_c[var_a];
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
        if (!arg2 > 0) {
        }
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   Unresolved_e4849b32(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4849b32(uint256 arg0) public returns (bool) {
        require(!arg0 > 0);
        address var_a = msg.sender;
        require(arg0 > storage_map_c[var_a]);
        require(!arg0 > storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        unresolved_18160ddd = unresolved_18160ddd - arg0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg0 * block.number) - ((arg0 * block.number) / 0x64));
        (bool success, bytes memory ret0) = address(store_e).transfer((arg0 * block.number) / 0x64);
        return 0x01;
        require(!arg0 > 0);
        require(arg0 > 0);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_c[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
}