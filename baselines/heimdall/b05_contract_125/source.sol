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
    
    
    /// @custom:selector    0xc0ee0b8a
    /// @custom:signature   Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public pure
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public pure {
    }
    
    /// @custom:selector    0x6ea056a9
    /// @custom:signature   Unresolved_6ea056a9(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_6ea056a9(address arg0, uint256 arg1) public returns (bool) {
        address var_b = address(arg0);
        require(address(store_a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_a / 0x01).{ value: 0 ether }Unresolved_3c18d318(var_b); // call
        require(!ret0.length < 0x20);
        (bool success, bytes memory ret0) = address(var_d.length).Unresolved_3c18d318(var_b); // delegatecall
        return success;
    }
}