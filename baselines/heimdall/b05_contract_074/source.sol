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
    uint256 public constant unresolved_e1657e0e = 1364068194842176056990105843868530818345537040110;
    uint256 public constant unresolved_3c050b7e = 1099038228979255526199648566126047870669894247189;
    
    address public unresolved_7548adf6;
    address public unresolved_8c958f53;
    address public unresolved_2eaee35e;
    address public unresolved_14a27d4c;
    address public unresolved_d77366a4;
    
    
    /// @custom:selector    0x25d89026
    /// @custom:signature   Unresolved_25d89026(address arg0, address arg1, uint256 arg2) public returns (bytes memory)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_25d89026(address arg0, address arg1, uint256 arg2) public returns (bytes memory) {
        address var_b = address(arg0);
        require(address(unresolved_7548adf6).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7548adf6).{ value: 0 ether }Unresolved_1e1401f8(var_b); // call
        require(!ret0.length < 0x40);
        return abi.encodePacked(var_e.length, var_h);
    }
    
    /// @custom:selector    0x2d23102d
    /// @custom:signature   Unresolved_2d23102d(address arg0, address arg1, uint256 arg2) public returns (bytes memory)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_2d23102d(address arg0, address arg1, uint256 arg2) public returns (bytes memory) {
        address var_b = address(arg0);
        require(address(unresolved_d77366a4).code.length);
        (bool success, bytes memory ret0) = address(unresolved_d77366a4).{ value: 0 ether }Unresolved_809a9e55(var_b); // call
        require(!ret0.length < 0x40);
        return abi.encodePacked(var_e.length, var_h);
    }
}