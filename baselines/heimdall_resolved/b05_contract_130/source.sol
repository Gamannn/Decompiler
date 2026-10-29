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
    uint256 public timeOut;
    uint256 public kBalance;
    address public lastBidder;
    uint256 public feeRate;
    address public TechnicalRise;
    
    
    /// @custom:selector    0xb60d4288
    /// @custom:signature   fund() public payable
    function fund() public payable {
        require(feeRate);
        kBalance = kBalance + (msg.value - (msg.value / feeRate));
        (bool success, bytes memory ret0) = address(TechnicalRise / 0x01).transfer(msg.value / feeRate);
        require(!(msg.value - (msg.value / feeRate)) < 0x232bff5f46c000);
        require(timeOut > block.timestamp);
        require(msg.value - (msg.value / feeRate));
        timeOut = timeOut + (0x526f1e874dd20000 / (msg.value - (msg.value / feeRate)));
        lastBidder = (address(msg.sender) * 0x01) | (uint96(lastBidder));
        (bool success, bytes memory ret0) = address(lastBidder / 0x01).transfer(kBalance - (msg.value - (msg.value / feeRate)));
        timeOut = timeOut + 0x78;
    }
}