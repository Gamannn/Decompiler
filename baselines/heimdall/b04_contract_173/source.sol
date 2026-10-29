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
    bytes32 store_f;
    address public unresolved_dfa78bf5;
    uint256 public unresolved_9c0df4f2;
    uint256 public unresolved_acd105d1;
    uint256 public unresolved_d21d2cd1;
    uint256 public unresolved_d8fe511f;
    
    
    /// @custom:selector    0x6418f643
    /// @custom:signature   Unresolved_6418f643() public
    function Unresolved_6418f643() public {
        require(address(unresolved_dfa78bf5) == (address(msg.sender)));
        require(block.timestamp > unresolved_acd105d1);
        unresolved_9c0df4f2 = 0;
        (bool success, bytes memory ret0) = address(unresolved_dfa78bf5).transfer(unresolved_9c0df4f2);
    }
    
    /// @custom:selector    0x3cf3a338
    /// @custom:signature   Unresolved_3cf3a338() public
    function Unresolved_3cf3a338() public {
        unresolved_d8fe511f = 0;
        (bool success, bytes memory ret0) = address(store_f).transfer(unresolved_d8fe511f);
    }
    
    /// @custom:selector    0xa00c3e72
    /// @custom:signature   Unresolved_a00c3e72() public payable
    function Unresolved_a00c3e72() public payable {
        require(!msg.value < 0x038d7ea4c68000);
        require(!block.timestamp > unresolved_acd105d1);
        unresolved_9c0df4f2 = unresolved_9c0df4f2 + ((msg.value * 0x08) / 0x0a);
        unresolved_d8fe511f = unresolved_d8fe511f + ((0x02 * msg.value) / 0x0a);
        unresolved_dfa78bf5 = (address(msg.sender)) | (uint96(unresolved_dfa78bf5));
        unresolved_acd105d1 = 0x0708 + block.timestamp;
        unresolved_d21d2cd1 = 0x01 + unresolved_d21d2cd1;
    }
}