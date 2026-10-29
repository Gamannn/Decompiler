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
    address public tokenContract;
    uint256 public tokenPrice;
    address public creator;
    uint256 public deadline;
    
    
    /// @custom:selector    0x63bd1d4a
    /// @custom:signature   payout() public
    function payout() public {
        (bool success, bytes memory ret0) = address(creator / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xec8ac4d8
    /// @custom:signature   buyTokens(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function buyTokens(address arg0) public payable {
        require(!block.timestamp < deadline);
        require(!tokenPrice > 0);
        require(tokenPrice);
        address var_b = address(arg0);
        require(address(tokenContract / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContract / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_d.length);
        require(tokenPrice > 0);
    }
    
    /// @custom:selector    0x195199f6
    /// @custom:signature   setDeadline(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setDeadline(uint256 arg0) public {
        if (!(address(msg.sender)) == (address(creator / 0x01))) {
            deadline = arg0;
        }
    }
    
    /// @custom:selector    0x91b7f5ed
    /// @custom:signature   setPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setPrice(uint256 arg0) public {
        if (!(address(msg.sender)) == (address(creator / 0x01))) {
            tokenPrice = arg0;
        }
    }
}