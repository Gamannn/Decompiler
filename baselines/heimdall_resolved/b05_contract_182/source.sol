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
    uint256 public buyPrice;
    address public owner;
    address public tokenAddress;
    uint256 public sellPrice;
    
    event BuyTransaction(uint256, uint256);
    event SellTransaction(uint256, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x3610724e
    /// @custom:signature   buyTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function buyTokens(uint256 arg0) public {
        require(buyPrice);
        require(!(arg0 / buyPrice) == 0);
        require(arg0 / buyPrice);
        require(((arg0 / buyPrice) * 0x64) / (arg0 / buyPrice) == 0x64);
        require(!(address(this).balance) < ((arg0 / buyPrice) * 0x64));
        address var_b = address(msg.sender);
        require(address(tokenAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenAddress / 0x01).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_e.length);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg0 / buyPrice) * 0x64);
        emit BuyTransaction((arg0 / buyPrice) * 0x64, arg0);
    }
    
    /// @custom:selector    0xb603cd80
    /// @custom:signature   killMe() public
    function killMe() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_b = address(this);
        require(address(tokenAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenAddress / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(tokenAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenAddress / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        selfdestruct(address(owner / 0x01));
    }
    
    /// @custom:selector    0x1e010439
    /// @custom:signature   getBalance(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getBalance(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0xfc6634b9
    /// @custom:signature   setSellPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setSellPrice(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        sellPrice = arg0;
    }
    
    /// @custom:selector    0x63ae8d6c
    /// @custom:signature   setBuyPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setBuyPrice(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        buyPrice = arg0;
    }
    
    /// @custom:selector    0x66829b16
    /// @custom:signature   changeToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeToken(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        tokenAddress = (address(arg0) * 0x01) | (uint96(tokenAddress));
    }
    
    /// @custom:selector    0xd3c9cc26
    /// @custom:signature   getTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getTokens(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_b = address(msg.sender);
        require(address(tokenAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenAddress / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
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
    
    /// @custom:selector    0x9904e174
    /// @custom:signature   sellTokens() public payable
    function sellTokens() public payable {
        require(!msg.value == 0);
        require(msg.value);
        require(((msg.value * sellPrice) / msg.value) == sellPrice);
        require(0x64);
        address var_b = address(this);
        require(address(tokenAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenAddress / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length < ((msg.value * sellPrice) / 0x64));
        var_b = address(msg.sender);
        require(address(tokenAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenAddress / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        emit SellTransaction(msg.value, (msg.value * sellPrice) / 0x64);
    }
}