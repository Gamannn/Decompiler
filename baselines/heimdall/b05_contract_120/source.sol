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
    bool public constant unresolved_c8c8bb2a = 0xBool(true);
    
    uint256 public unresolved_341776d9;
    bytes32 store_k;
    mapping(bytes32 => bytes32) storage_map_e;
    bytes32 store_a;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public unresolved_313ce567;
    bytes32 store_i;
    address public unresolved_8da5cb5b;
    bytes32 store_f;
    mapping(bytes32 => bytes32) storage_map_d;
    address public unresolved_d4ee1d90;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    event Event_8be0079c();
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   Unresolved_06fdde03() public view returns (string memory)
    function Unresolved_06fdde03() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                var_c = 0x03;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        require(!arg0 > unresolved_18160ddd);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        require(!address(this) == (address(arg0)));
        address var_a = msg.sender;
        require(!arg1 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
        var_a = address(this);
        require(!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]);
        require(!arg1);
        require(arg1);
        require(((0x0186a0 * arg1) / arg1) == 0x0186a0);
        require((arg1 + storage_map_d[var_a]) > 0);
        require(arg1 + storage_map_d[var_a]);
        require(!arg1);
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        require(!arg2 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        var_e = address(arg0);
        storage_map_e[var_e] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        address var_g = msg.sender;
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0xe1d1f81b
    /// @custom:signature   Unresolved_e1d1f81b() public returns (bool)
    function Unresolved_e1d1f81b() public returns (bool) {
        require(address(store_f / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_f / 0x01).Unresolved_59e02dd7(var_b); // staticcall
        require(!ret0.length < 0x40);
        return abi.encodePacked(var_c.length, (var_f));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = msg.sender;
        require(!arg2 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_d[var_a]) < storage_map_d[var_a]);
        var_a = address(arg1);
        storage_map_d[var_a] = arg2 + storage_map_d[var_a];
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x52375bb1
    /// @custom:signature   Unresolved_52375bb1() public view returns (uint256)
    function Unresolved_52375bb1() public view returns (uint256) {
        address var_a = address(this);
        return abi.encodePacked(address(this).balance, storage_map_d[var_a]);
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool) {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        address var_b = address(unresolved_8da5cb5b);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   Unresolved_95d89b41() public view returns (string memory)
    function Unresolved_95d89b41() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_i)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_i)))) / 0x02) {
            if (0x1f < (store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_i))) / 0x02)) {
                var_c = 0x02;
                if ((var_a + 0x20) + (store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_i))) / 0x02) > (0x20 + (var_a + 0x20))) {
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
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xf04961ba
    /// @custom:signature   Unresolved_f04961ba(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f04961ba(uint256 arg0) public view {
        address var_a = address(this);
        require(!(arg0 + storage_map_d[var_a]) < storage_map_d[var_a]);
        require(!arg0);
        require(arg0);
        require(((0x0186a0 * arg0) / arg0) == 0x0186a0);
        require((arg0 + storage_map_d[var_a]) > 0);
        require(arg0 + storage_map_d[var_a]);
        require(!arg0);
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   Unresolved_79ba5097() public
    function Unresolved_79ba5097() public {
        require(msg.sender == (address(unresolved_d4ee1d90)));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(unresolved_d4ee1d90));
        unresolved_8da5cb5b = (address(unresolved_d4ee1d90)) | (uint96(unresolved_8da5cb5b));
        unresolved_d4ee1d90 = uint96(unresolved_d4ee1d90);
    }
    
    /// @custom:selector    0x09c1a71a
    /// @custom:signature   Unresolved_09c1a71a() public view
    function Unresolved_09c1a71a() public view {
        require(msg.value);
        require(((0x0186a0 * msg.value) / msg.value) == 0x0186a0);
        require(address(this).balance > 0);
        require(address(this).balance);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x15c19500
    /// @custom:signature   Unresolved_15c19500() public view returns (bytes memory)
    function Unresolved_15c19500() public view returns (bytes memory) {
        uint256 var_a = var_a + (uint248(address(address(this)).code.length + 0x3f));
        if (!var_a.length) {
            return abi.encodePacked(0x20, var_a.length);
            return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_d4ee1d90 = (address(arg0)) | (uint96(unresolved_d4ee1d90));
    }
}