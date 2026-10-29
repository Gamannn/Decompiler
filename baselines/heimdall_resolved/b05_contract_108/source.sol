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
    uint256 public constant BASEPRICE = 10000000000000000;
    
    uint256 public currentPrice;
    address public owner;
    string public message;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x26eda1ac
    /// @custom:signature   Unresolved_26eda1ac(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_26eda1ac(uint256 arg0) public payable {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(!msg.value < currentPrice);
        require(!msg.value > currentPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - currentPrice);
        currentPrice = 0x2386f26fc10000 + currentPrice;
        require(!var_a.length > 0xff);
        var_d = 0x02;
        if (0x1f < var_a.length) {
            message = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!message)) - 0x01) & (message) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public payable
    function withdraw() public payable {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x0bc9c89c
    /// @custom:signature   removeMessage() public
    function removeMessage() public {
        require(address(owner) == (address(msg.sender)));
        uint256 var_a = var_a + 0x20;
        var_c = 0x02;
        if (0x1f < var_a.length) {
            message = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    if (!(keccak256(var_c) + ((0x1f + (((0x0100 * (!message)) - 0x01) & (message) / 0x02)) / 0x20)) > keccak256(var_c)) {
                    }
                }
            }
        }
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
}