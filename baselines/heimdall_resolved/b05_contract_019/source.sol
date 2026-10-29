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
    address store_a;
    
    event LogUpgrade(address, uint256, uint256);
    event LogEtherReceived(address, uint256, uint256);
    
    /// @custom:selector    0x0900f010
    /// @custom:signature   upgrade(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function upgrade(address arg0) public {
        require(address(store_a / 0x0100) == (address(msg.sender)));
        store_a = 0x01 | (uint248(store_a));
        uint256 var_b = address(this).balance;
        emit LogUpgrade(address(arg0), address(this).balance, block.timestamp);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_b }receiveEther(); // call
    }
    
    /// @custom:selector    0x3f5a0bdd
    /// @custom:signature   selfDestruct(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function selfDestruct(address arg0) public {
        require(address(store_a / 0x0100) == (address(msg.sender)));
        require(bytes1(store_a));
        selfdestruct(address(arg0));
    }
    
    /// @custom:selector    0x79cb5a2f
    /// @custom:signature   setEtheraffle(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setEtheraffle(address arg0) public {
        require(address(store_a / 0x0100) == (address(msg.sender)));
        store_a = (uint96(store_a)) | (0x0100 * (address(arg0)));
    }
    
    /// @custom:selector    0xa3912ec8
    /// @custom:signature   receiveEther() public view
    function receiveEther() public view {
        emit LogEtherReceived(address(msg.sender), msg.value, block.timestamp);
    }
}