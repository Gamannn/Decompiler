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
    string public constant unresolved_06fdde03 = "AIgatha Token";
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "ATH";
    
    uint256 public unresolved_0b97bc86;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public unresolved_18160ddd;
    bool public unresolved_92ff0d31;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_8da5cb5b;
    address public unresolved_521eb273;
    bool public unresolved_6f3921ee;
    uint256 public unresolved_078fd9ea;
    uint256 public unresolved_c24a0f8b;
    uint256 public unresolved_4042b66f;
    uint256 public unresolved_42cde4e8;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    event Event_db2d10a5();
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(arg1 == 0);
        var_d = address(arg0);
        require(storage_map_a[var_d] == 0);
        var_d = address(arg0);
        storage_map_a[var_d] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_00000000(var_g); // call
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        require(bytes1(unresolved_92ff0d31 / 0x01));
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_b[var_a] + arg2) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xb753a98c
    /// @custom:signature   Unresolved_b753a98c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b753a98c(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(unresolved_521eb273 / 0x01);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(unresolved_521eb273 / 0x01);
        if (!arg1 > storage_map_b[var_a]) {
            var_a = address(unresolved_521eb273 / 0x01);
            storage_map_b[var_a] = storage_map_b[var_a] - arg1;
            var_a = address(arg0);
            if (!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]) {
                var_a = address(arg0);
                storage_map_b[var_a] = storage_map_b[var_a] + arg1;
                emit Event_db2d10a5(address(arg0), arg1);
            }
        }
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(unresolved_521eb273 / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xb52e0dc8
    /// @custom:signature   Unresolved_b52e0dc8(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b52e0dc8(uint256 arg0) public view returns (uint256) {
        if (!arg0 < unresolved_0b97bc86) {
            return 0;
            if (!arg0 < (unresolved_0b97bc86 + 0x13c680)) {
                return 0x2710;
                return 0x2904;
            }
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(arg1 == 0);
        var_a = address(arg0);
        require(storage_map_b[var_a] == 0);
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xe72b6091
    /// @custom:signature   Unresolved_e72b6091() public
    function Unresolved_e72b6091() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(block.timestamp < unresolved_0b97bc86);
        require(block.timestamp < unresolved_0b97bc86);
        require(block.timestamp < unresolved_0b97bc86);
        require(!bytes1(unresolved_6f3921ee / 0x01));
        var_a = 0xbeef;
        require((unresolved_078fd9ea - storage_map_b[var_a]) < unresolved_42cde4e8);
        unresolved_6f3921ee = (0x01 * 0x01) | (uint248(unresolved_6f3921ee));
        unresolved_c24a0f8b = unresolved_c24a0f8b + 0x4f1a00;
        var_a = 0xbeef;
        require(!storage_map_b[var_a] > 0);
        if (block.timestamp > unresolved_c24a0f8b) {
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        if (address(arg0) == 0) {
            unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
        }
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        address var_a = address(msg.sender);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(bytes1(unresolved_92ff0d31 / 0x01));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   Unresolved_79cc6790(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79cc6790(address arg0, uint256 arg1) public {
        var_a = address(msg.sender);
        if (!arg1 > storage_map_b[var_a]) {
            var_a = address(msg.sender);
            storage_map_b[var_a] = storage_map_b[var_a] - arg1;
            var_a = address(arg0);
            if (!arg1 > storage_map_b[var_a]) {
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x5c658165
    /// @custom:signature   Unresolved_5c658165(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_5c658165(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x4bb278f3
    /// @custom:signature   Unresolved_4bb278f3() public
    function Unresolved_4bb278f3() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(block.timestamp < unresolved_0b97bc86);
        require(block.timestamp < unresolved_0b97bc86);
        require(block.timestamp < unresolved_0b97bc86);
        address var_a = address(unresolved_521eb273 / 0x01);
        require(!(storage_map_b[var_a] + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(unresolved_521eb273 / 0x01);
        storage_map_b[var_a] = storage_map_b[var_a] + storage_map_b[var_a];
        var_a = 0xbeef;
        storage_map_b[var_a] = 0;
        unresolved_92ff0d31 = (0x01 * 0x01) | (uint248(unresolved_92ff0d31));
        var_a = 0xbeef;
        require(!storage_map_b[var_a] > 0);
        if (block.timestamp > unresolved_c24a0f8b) {
        }
    }
}