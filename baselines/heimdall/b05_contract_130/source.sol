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
    uint256 public unresolved_614d85e1;
    uint256 public unresolved_bfbfa8e4;
    address public unresolved_8547af30;
    uint256 public unresolved_978bbdb9;
    address public unresolved_1be22528;
    
    
    /// @custom:selector    0xb60d4288
    /// @custom:signature   Unresolved_b60d4288() public payable
    function Unresolved_b60d4288() public payable {
        require(unresolved_978bbdb9);
        unresolved_bfbfa8e4 = unresolved_bfbfa8e4 + (msg.value - (msg.value / unresolved_978bbdb9));
        (bool success, bytes memory ret0) = address(unresolved_1be22528 / 0x01).transfer(msg.value / unresolved_978bbdb9);
        require(!(msg.value - (msg.value / unresolved_978bbdb9)) < 0x232bff5f46c000);
        require(unresolved_614d85e1 > block.timestamp);
        require(msg.value - (msg.value / unresolved_978bbdb9));
        unresolved_614d85e1 = unresolved_614d85e1 + (0x526f1e874dd20000 / (msg.value - (msg.value / unresolved_978bbdb9)));
        unresolved_8547af30 = (address(msg.sender) * 0x01) | (uint96(unresolved_8547af30));
        (bool success, bytes memory ret0) = address(unresolved_8547af30 / 0x01).transfer(unresolved_bfbfa8e4 - (msg.value - (msg.value / unresolved_978bbdb9)));
        unresolved_614d85e1 = unresolved_614d85e1 + 0x78;
    }
}