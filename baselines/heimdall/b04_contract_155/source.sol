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
    
    event Event_4b836181();
    event Event_f4546827();
    event Event_1929f42f();
    event Event_f279e6a1();
    
    /// @custom:selector    0x5776af28
    /// @custom:signature   Unresolved_5776af28(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_5776af28(address arg0, uint256 arg1, uint256 arg2) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_f4546827(address(arg0), arg1, arg2);
    }
    
    /// @custom:selector    0x52180208
    /// @custom:signature   Unresolved_52180208(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_52180208(address arg0, uint256 arg1) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xedca914c
    /// @custom:signature   Unresolved_edca914c() public view
    function Unresolved_edca914c() public view {
        require(!address(msg.sender).code.length, "please use right buy value");
        require(msg.value == 0x038d7ea4c68000, "please use right buy value");
        emit Event_4b836181(msg.sender);
    }
    
    /// @custom:selector    0xb5c5f672
    /// @custom:signature   Unresolved_b5c5f672(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_b5c5f672(address arg0, uint256 arg1, uint256 arg2) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_f279e6a1(address(arg0), arg1, arg2);
    }
    
    /// @custom:selector    0x6d32028d
    /// @custom:signature   Unresolved_6d32028d(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_6d32028d(address arg0, uint256 arg1, uint256 arg2) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_1929f42f(address(arg0), arg1, arg2);
    }
}