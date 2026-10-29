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
    string public unresolved_06fdde03;
    string public unresolved_95d89b41;
    bool public unresolved_313ce567;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_da0239a6;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Event_8c5be1e5();
    event Event_ddf252ad();
    event Event_8be0079c();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        require(!arg1 == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_d[var_a] + arg1) < storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x40c10f19
    /// @custom:signature   Unresolved_40c10f19(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_40c10f19(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        address var_a = address(this);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(this);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(this);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_d[var_a] + arg1) < storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        var_a = address(this);
        unresolved_da0239a6 = storage_map_d[var_a];
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        require(!arg2 == 0);
        address var_a = address(arg0);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_d[var_a] + arg2) < storage_map_d[var_a]);
        var_a = address(arg1);
        storage_map_d[var_a] = storage_map_d[var_a] + arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
}