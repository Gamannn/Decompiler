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
    uint256 public unresolved_8ee3f72f;
    bytes32 store_a;
    
    
    /// @custom:selector    0x57ea89b6
    /// @custom:signature   Unresolved_57ea89b6() public
    function Unresolved_57ea89b6() public {
        require(address(store_a) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(store_a).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xb4e1e06e
    /// @custom:signature   Unresolved_b4e1e06e(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b4e1e06e(uint256 arg0) public payable {
        require(msg.value < (address(this).balance));
        require(!msg.value > 0x016345785d8a0000);
        require(arg0 > 0x270f);
        require(arg0 > 0x270f);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance + msg.value);
    }
}