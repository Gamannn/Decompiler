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
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    address public owner;
    uint256 public mintarget;
    
    event Withdrawn(address, uint256);
    
    /// @custom:selector    0x248e1993
    /// @custom:signature   setMinTarget(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMinTarget(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        mintarget = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0x54876921
    /// @custom:signature   withdrawMoney(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawMoney(uint256 arg0) public returns (bool) {
        require(!arg0 > 0);
        var_a = address(msg.sender);
        require(storage_map_c[var_a] < storage_map_c[var_a]);
        require(!storage_map_c[var_a] < storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        require(0x64);
        var_a = address(owner / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + ((arg0 * 0x02) / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 - ((arg0 * 0x02) / 0x64));
        emit Withdrawn(address(msg.sender), arg0);
        return 0x01;
        require(!arg0 > 0);
        require(arg0 > 0);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0xb480eac0
    /// @custom:signature   setTarget(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTarget(uint256 arg0) public returns (bool) {
        require(arg0 < mintarget);
        require(!arg0 < mintarget);
        address var_a = address(msg.sender);
        storage_map_c[var_a] = arg0;
        return 0x01;
        var_a = address(msg.sender);
        require(storage_map_c[var_a] > 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0x562c4784
    /// @custom:signature   targets(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function targets(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
}