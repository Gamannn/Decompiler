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
    address public latestBidder;
    uint256 public addTime;
    uint256 public endTime;
    address public latestWinner;
    address public owner;
    
    event Bid(address, uint256, uint256, uint256);
    
    /// @custom:selector    0x1998aeef
    /// @custom:signature   bid() public payable
    function bid() public payable {
        require(msg.value == 0x11c37937e08000);
        require(!endTime == 0);
        require(endTime == 0);
        require(!endTime > block.timestamp);
        addTime = addTime - 0x0a;
        endTime = block.timestamp + addTime;
        latestBidder = (address(msg.sender) * 0x01) | (uint96(latestBidder));
        emit Bid(address(latestBidder / 0x01), endTime, addTime, address(this).balance);
        require(addTime == 0);
        require(!addTime == 0);
        latestWinner = (address(latestBidder / 0x01) * 0x01) | (uint96(latestWinner));
        addTime = 0x1c20;
        endTime = block.timestamp + addTime;
        latestBidder = (address(msg.sender) * 0x01) | (uint96(latestBidder));
        require(0x14);
        emit Bid(address(latestBidder / 0x01), endTime, addTime, ((address(this).balance / 0x14) * 0x11) + 0x11c37937e08000);
        require(0x14);
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer((address(this).balance / 0x14) * 0x01);
        require(0x0a);
        (bool success, bytes memory ret0) = address(latestWinner / 0x01).transfer(((address(this).balance - 0x11c37937e08000) / 0x0a) * 0x08);
        if (endTime > block.timestamp) {
            if (addTime == 0) {
            }
            endTime = block.timestamp + addTime;
            if (endTime == 0) {
                require(endTime > block.timestamp);
            }
        }
    }
}