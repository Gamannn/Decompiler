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
    address public tokenReward;
    uint256 public TokensPerETH;
    address public owner;
    
    event FundTransfer(address, uint256, bool);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   destroy() public
    function destroy() public {
        require(address(owner) == (address(msg.sender)));
        selfdestruct(address(owner));
    }
    
    /// @custom:selector    0x94679ce7
    /// @custom:signature   changeEtherPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeEtherPrice(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        TokensPerETH = (arg0 * 0x96) / 0x7d;
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   withdraw(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdraw(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(arg0 * 0x2386f26fc10000);
        emit FundTransfer(address(owner), arg0 * 0x2386f26fc10000, 0);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(address(arg0));
        emit OwnershipTransferred(address(owner), address(arg0));
        owner = (address(arg0)) | (uint96(owner));
    }
    
    /// @custom:selector    0x06b091f9
    /// @custom:signature   withdrawTokens(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdrawTokens(address arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        address var_b = address(owner);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
    }
}