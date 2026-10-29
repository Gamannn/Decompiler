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
    address public adminAddress_1;
    address public adminAddress_2;
    address public adminAddress_3;
    address public token;
    
    
    /// @custom:selector    0x741ad7a3
    /// @custom:signature   transferDividends() public
    function transferDividends() public {
        require(msg.sender == (address(adminAddress_1)));
        require(msg.sender == (address(adminAddress_2)));
        require(msg.sender == (address(adminAddress_3)));
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ value: address(this).balance }sendDividends(); // call
    }
}