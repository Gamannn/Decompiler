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
    address public unresolved_23be605d;
    address public unresolved_b04c6a0b;
    address public unresolved_3b6e4ba0;
    address public unresolved_fc0c546a;
    
    
    /// @custom:selector    0x741ad7a3
    /// @custom:signature   Unresolved_741ad7a3() public
    function Unresolved_741ad7a3() public {
        require(msg.sender == (address(unresolved_23be605d)));
        require(msg.sender == (address(unresolved_b04c6a0b)));
        require(msg.sender == (address(unresolved_3b6e4ba0)));
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ value: address(this).balance }Unresolved_a8fc32de(var_b); // call
    }
}