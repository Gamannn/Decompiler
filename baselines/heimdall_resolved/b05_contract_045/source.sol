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
    address public implementation;
    
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   drain() public
    function drain() public {
        require(msg.sender == (address(implementation)), "Only the contract implementation may perform this action");
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        if (ret0.length == 0) {
        }
    }
}