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
    address public savior;
    uint256 public blessings;
    uint256 public doomsday;
    uint256 public lifePoints;
    uint256 public tithes;
    
    
    /// @custom:selector    0x6418f643
    /// @custom:signature   ClaimBlessings() public
    function ClaimBlessings() public {
        require(address(savior) == (address(msg.sender)));
        require(block.timestamp > doomsday);
        blessings = 0;
        (bool success, bytes memory ret0) = address(savior).transfer(blessings);
    }
    
    /// @custom:selector    0x3cf3a338
    /// @custom:signature   WithdrawTithes() public
    function WithdrawTithes() public {
        tithes = 0;
        (bool success, bytes memory ret0) = address(store_f).transfer(tithes);
    }
    
    /// @custom:selector    0xa00c3e72
    /// @custom:signature   ExtendLife() public payable
    function ExtendLife() public payable {
        require(!msg.value < 0x038d7ea4c68000);
        require(!block.timestamp > doomsday);
        blessings = blessings + ((msg.value * 0x08) / 0x0a);
        tithes = tithes + ((0x02 * msg.value) / 0x0a);
        savior = (address(msg.sender)) | (uint96(savior));
        doomsday = 0x0708 + block.timestamp;
        lifePoints = 0x01 + lifePoints;
    }
}