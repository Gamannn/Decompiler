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
    mapping(bytes32 => bytes32) storage_map_g;
    string public unresolved_06fdde03;
    address public unresolved_8da5cb5b;
    string public unresolved_95d89b41;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_313ce567;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public unresolved_2ff2e9dc;
    
    event Event_e19260af();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        uint256 var_a = var_a + 0x20;
        uint256 var_b = 0;
        address var_c = address(msg.sender);
        require(!arg1 > storage_map_c[var_c]);
        var_c = address(msg.sender);
        storage_map_c[var_c] = storage_map_c[var_c] - arg1;
        var_c = address(arg0);
        require(!(arg1 + storage_map_c[var_c]) < storage_map_c[var_c]);
        var_c = address(arg0);
        storage_map_c[var_c] = arg1 + storage_map_c[var_c];
        require(!(address(arg0).code.length) > 0);
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        emit Event_e19260af(address(msg.sender), address(arg0), keccak256(var_i), arg1);
        emit Event_e19260af(address(msg.sender), address(arg0), keccak256(var_i), arg1);
        address var_k = address(msg.sender);
        uint256 var_l = arg1;
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_c0ee0b8a(var_k, var_l); // call
        require(var_a.length < 0x20);
        emit Event_e19260af(address(msg.sender), address(arg0), keccak256(var_i), arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_00000000(var_k, var_l); // call
    }
    
    /// @custom:selector    0xbe45fd62
    /// @custom:signature   Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public {
        uint256 var_a = var_a + ((0x20 * ((arg2 + 0x1f) / 0x20)) + 0x20);
        address var_d = address(msg.sender);
        require(!arg1 > storage_map_d[var_d]);
        var_d = address(msg.sender);
        storage_map_d[var_d] = storage_map_d[var_d] - arg1;
        var_d = address(arg0);
        require(!(arg1 + storage_map_d[var_d]) < storage_map_d[var_d]);
        var_d = address(arg0);
        storage_map_d[var_d] = arg1 + storage_map_d[var_d];
        require(!(address(arg0).code.length) > 0);
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        emit Event_e19260af(address(msg.sender), address(arg0), keccak256(var_j), arg1);
        emit Event_e19260af(address(msg.sender), address(arg0), keccak256(var_j), arg1);
        address var_l = address(msg.sender);
        uint256 var_m = arg1;
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_c0ee0b8a(var_l, var_m); // call
        require(var_a.length < 0x20);
        emit Event_e19260af(address(msg.sender), address(arg0), keccak256(var_j), arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_00000000(var_l, var_m); // call
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_g[var_a];
    }
}