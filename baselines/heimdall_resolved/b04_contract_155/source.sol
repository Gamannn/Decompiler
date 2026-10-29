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
    
    event BuyTicket(address);
    event SharedAward(address, uint256, uint256);
    event BigAward(address, uint256, uint256);
    event Withdraw(address, uint256, uint256);
    
    /// @custom:selector    0x5776af28
    /// @custom:signature   shardAward(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function shardAward(address arg0, uint256 arg1, uint256 arg2) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit SharedAward(address(arg0), arg1, arg2);
    }
    
    /// @custom:selector    0x52180208
    /// @custom:signature   take(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function take(address arg0, uint256 arg1) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xedca914c
    /// @custom:signature   buyTicket() public view
    function buyTicket() public view {
        require(!address(msg.sender).code.length, "please use right buy value");
        require(msg.value == 0x038d7ea4c68000, "please use right buy value");
        emit BuyTicket(msg.sender);
    }
    
    /// @custom:selector    0xb5c5f672
    /// @custom:signature   withdraw(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function withdraw(address arg0, uint256 arg1, uint256 arg2) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Withdraw(address(arg0), arg1, arg2);
    }
    
    /// @custom:selector    0x6d32028d
    /// @custom:signature   bigAward(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function bigAward(address arg0, uint256 arg1, uint256 arg2) public {
        require(msg.sender == (address(store_a)), "only for admin");
        var_d = var_d;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit BigAward(address(arg0), arg1, arg2);
    }
}