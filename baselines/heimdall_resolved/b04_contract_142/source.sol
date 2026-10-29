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
    uint256 public maxLength;
    string public message;
    uint256 public priceInWei;
    address public owner;
    
    event MessageSet(string, uint256, uint256, address);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x4ed3885e
    /// @custom:signature   Unresolved_4ed3885e(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4ed3885e(uint256 arg0) public payable {
        require(!msg.value < priceInWei);
        require(!(arg0) > maxLength);
        emit MessageSet((0x20 + (0x20 + (0x20 + (0x20 + var_e)))) - var_e, priceInWei, priceInWei * 0x02, address(msg.sender), (arg0));
        priceInWei = priceInWei * 0x02;
        var_h = 0x01;
        if (0x1f < (arg0)) {
            message = var_h + (arg0 + (arg0));
            if (!arg0) {
                if (!((0x20 + (0x04 + arg0)) + (arg0)) > (0x20 + (0x04 + arg0))) {
                    if (!(keccak256(var_h) + ((0x1f + (((0x0100 * (!message)) - 0x01) & (message) / 0x02)) / 0x20)) > keccak256(var_h)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        emit OwnershipTransferred(address(owner / 0x01), address(arg0));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
    
    /// @custom:selector    0xf3fef3a3
    /// @custom:signature   withdraw(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdraw(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(this).balance) < arg1);
        require(!(address(arg0)) == 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
}