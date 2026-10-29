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
    address public unresolved_03999795;
    
    
    /// @custom:selector    0xab5783c4
    /// @custom:signature   Unresolved_ab5783c4(bool arg0) public payable
    /// @param              arg0 ["bool", "uint8", "bytes1", "int8"]
    function Unresolved_ab5783c4(bool arg0) public payable {
        require(address(msg.sender) == (address(unresolved_03999795 / 0x010000)));
        unresolved_03999795 = (0x01 * 0x0100) | (uint248(unresolved_03999795));
        unresolved_03999795 = (bytes1(arg0) * 0x01) | (uint248(unresolved_03999795));
        require(!msg.value > 0x038d7ea4c68000);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xf1b6315e
    /// @custom:signature   Unresolved_f1b6315e(bool arg0) public payable
    /// @param              arg0 ["bool", "uint8", "bytes1", "int8"]
    function Unresolved_f1b6315e(bool arg0) public payable {
        if (!(unresolved_03999795 / 0x01) == 0) {
            unresolved_03999795 = (bytes1(arg0) * 0x01) | (uint248(unresolved_03999795));
            unresolved_03999795 = (address(msg.sender) * 0x010000) | (uint96(unresolved_03999795));
        }
    }
    
    /// @custom:selector    0xb2c3609b
    /// @custom:signature   Unresolved_b2c3609b(bool arg0) public payable
    /// @param              arg0 ["bool", "uint8", "bytes1", "int8"]
    function Unresolved_b2c3609b(bool arg0) public payable {
        require(address(msg.sender) == (address(tx.origin)));
        require(!(bytes1(unresolved_03999795 / 0x01)) == (bytes1(arg0)));
        require(!(bytes1(unresolved_03999795 / 0x01)) == (bytes1(arg0)));
        require(!(bytes1(unresolved_03999795 / 0x01)) == (bytes1(arg0)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        unresolved_03999795 = (0x01 * 0x0100) | (uint248(unresolved_03999795));
        if (unresolved_03999795 / 0x0100) {
            if (!msg.value > 0x038d7ea4c68000) {
            }
        }
    }
}