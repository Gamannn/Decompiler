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
    bytes32 store_u;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public unresolved_c465a3db;
    uint256 public unresolved_9d5f9dfb;
    bytes public unresolved_4d1d03d1;
    uint256 public unresolved_4a7781d9;
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_g;
    uint256 public unresolved_18160ddd;
    bytes32 store_a;
    uint256 public unresolved_54aeebe4;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_fc884712;
    uint256 public unresolved_a695cb7f;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_ced4138a;
    uint256 public unresolved_af5f65ee;
    uint256 public unresolved_7d170283;
    address public unresolved_d4ee1d90;
    bool public unresolved_313ce567;
    uint256 public unresolved_15d8f7e4;
    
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
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        require(!arg2 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        var_e = address(arg0);
        storage_map_c[var_e] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        address var_g = msg.sender;
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x069f5bdd
    /// @custom:signature   Unresolved_069f5bdd(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_069f5bdd(address arg0) public {
        require(unresolved_15d8f7e4 > block.number);
        require(!unresolved_15d8f7e4 > block.number);
        require(unresolved_54aeebe4 < unresolved_c465a3db);
        require(unresolved_54aeebe4 < unresolved_c465a3db);
        unresolved_54aeebe4 = 0x01 + unresolved_54aeebe4;
        require(address(arg0) == msg.sender);
        address var_a = address(arg0);
        require(!storage_map_g[var_a]);
        require(!address(arg0));
        require(0x04);
        var_a = address(this);
        require(!(unresolved_fc884712 / 0x04) > storage_map_g[var_a]);
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] - (unresolved_fc884712 / 0x04);
        var_a = address(arg0);
        require(!((unresolved_fc884712 / 0x04) + storage_map_g[var_a]) < storage_map_g[var_a]);
        require(!unresolved_c465a3db);
        require(!block.number > unresolved_a695cb7f);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!arg2 > storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        var_a = msg.sender;
        require(!arg2 > storage_map_g[var_a]);
        var_a = msg.sender;
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_g[var_a]) < storage_map_g[var_a]);
        var_a = address(arg1);
        storage_map_g[var_a] = arg2 + storage_map_g[var_a];
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x76f25a84
    /// @custom:signature   Unresolved_76f25a84(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_76f25a84(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_15d8f7e4 = arg0;
        unresolved_a695cb7f = arg1;
        unresolved_fc884712 = arg2;
        unresolved_c465a3db = arg3;
        unresolved_54aeebe4 = 0;
    }
    
    /// @custom:selector    0x1dc4f9ea
    /// @custom:signature   Unresolved_1dc4f9ea(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    function Unresolved_1dc4f9ea(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_4d1d03d1 = arg0;
        unresolved_ced4138a = arg1;
        unresolved_9d5f9dfb = arg2;
        unresolved_4a7781d9 = arg3;
        unresolved_af5f65ee = arg4;
        unresolved_7d170283 = 0;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   Unresolved_79ba5097() public
    function Unresolved_79ba5097() public {
        require(msg.sender == (address(unresolved_d4ee1d90)));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(unresolved_d4ee1d90));
        unresolved_8da5cb5b = (address(unresolved_d4ee1d90)) | (uint96(unresolved_8da5cb5b));
        unresolved_d4ee1d90 = uint96(unresolved_d4ee1d90);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_g[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_d4ee1d90 = (address(arg0)) | (uint96(unresolved_d4ee1d90));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        require(!arg1 > storage_map_g[var_a]);
        var_a = msg.sender;
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_g[var_a]) < storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = arg1 + storage_map_g[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_g[var_a];
    }
    
    /// @custom:selector    0x616eb638
    /// @custom:signature   Unresolved_616eb638() public
    function Unresolved_616eb638() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   Unresolved_95d89b41() public view returns (string memory)
    function Unresolved_95d89b41() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_u)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_u)))) / 0x02) {
            if (0x1f < (store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_u))) / 0x02)) {
                var_c = 0x02;
                if ((var_a + 0x20) + (store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_u))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6643ef9f
    /// @custom:signature   Unresolved_6643ef9f(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_6643ef9f(address arg0) public payable {
        require(unresolved_4d1d03d1 > block.number);
        require(!unresolved_4d1d03d1 > block.number);
        require(unresolved_7d170283 < unresolved_af5f65ee);
        require(unresolved_7d170283 < unresolved_af5f65ee);
        require(!unresolved_9d5f9dfb);
        require(unresolved_4a7781d9);
        unresolved_7d170283 = 0x01 + unresolved_7d170283;
        require(address(arg0) == msg.sender);
        address var_a = address(arg0);
        require(!storage_map_g[var_a]);
        require(!address(arg0));
        var_a = address(this);
        require(!((unresolved_9d5f9dfb * (msg.value / unresolved_4a7781d9)) / 0x02) > storage_map_g[var_a]);
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] - ((unresolved_9d5f9dfb * (msg.value / unresolved_4a7781d9)) / 0x02);
        var_a = address(arg0);
        require(!(((unresolved_9d5f9dfb * (msg.value / unresolved_4a7781d9)) / 0x02) + storage_map_g[var_a]) < storage_map_g[var_a]);
        if (unresolved_4a7781d9) {
            unresolved_7d170283 = 0x01 + unresolved_7d170283;
            require(unresolved_4a7781d9);
        }
        require(!unresolved_af5f65ee);
        require(!block.number > unresolved_ced4138a);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_g[var_a];
    }
}