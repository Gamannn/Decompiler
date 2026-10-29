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
    address public owner;
    uint256 public weiPerWholeToken;
    uint256 public tokenDecimals;
    uint256 public unburnedTypeTokens;
    address public typeToken;
    address public burnAddress;
    
    
    /// @custom:selector    0x40477126
    /// @custom:signature   exchangeTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function exchangeTokens(uint256 arg0) public {
        address var_b = address(msg.sender);
        require(address(typeToken / 0x01).code.length);
        (bool success, bytes memory ret0) = address(typeToken / 0x01).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_e.length);
        require(!arg0 == 0);
        require(arg0);
        require(((arg0 * 0x3b9aca00) / arg0) == 0x3b9aca00);
        require(unburnedTypeTokens);
        require(0x0a);
        require(0x05f5e100);
    }
    
    /// @custom:selector    0xc97ca645
    /// @custom:signature   updateWeiPerWholeToken(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function updateWeiPerWholeToken(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        weiPerWholeToken = arg0;
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
}