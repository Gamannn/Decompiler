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
    bytes32 store_a;
    
    event Lambo(uint256);
    
    /// @custom:selector    0x4584afe5
    /// @custom:signature   buyLambo() public
    function buyLambo() public {
        require(!block.timestamp > 0x7ab5de00);
        require(address(msg.sender) == (address(store_a / 0x01)));
        emit Lambo(address(this).balance);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        require(block.timestamp > 0x7ab5de00);
    }
}