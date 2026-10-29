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
    address public token;
    bytes32 store_c;
    address public owner;
    uint256 public totalRise;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x05ab421d
    /// @custom:signature   sendTokens(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function sendTokens(address arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(var_d.length > arg1);
        var_a = 0;
        var_c = address(arg0);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        var_a = 0;
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ gas: gasleft() - 0x02c6, value: var_a ether }getPriceWithBonus(); // call
        if (arg1) {
            if (arg1) {
                if (((var_d.length * arg1) / arg1) == var_d.length) {
                    if (!((var_d.length * arg1) + totalRise) < totalRise) {
                        totalRise = (var_d.length * arg1) + totalRise;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xa035b1fe
    /// @custom:signature   price() public returns (uint256)
    function price() public returns (uint256) {
        uint256 var_a = 0;
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ gas: gasleft() - 0x02c6, value: var_a ether }getPrice(); // call
        return var_c.length;
    }
    
    /// @custom:selector    0xb52a5851
    /// @custom:signature   burnUnsold() public returns (uint256)
    function burnUnsold() public returns (uint256) {
        require(address(owner) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        var_c = var_d.length;
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }burn(var_c); // call
        return var_d.length;
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public returns (bool)
    function withdraw() public returns (bool) {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(store_c).transfer(address(this).balance);
        return success;
    }
    
    /// @custom:selector    0x1d211d74
    /// @custom:signature   tokensToSale() public returns (uint256)
    function tokensToSale() public returns (uint256) {
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        return var_d.length;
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
    
    /// @custom:selector    0xfc3880ae
    /// @custom:signature   priceWithBonus() public returns (uint256)
    function priceWithBonus() public returns (uint256) {
        uint256 var_a = 0;
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ gas: gasleft() - 0x02c6, value: var_a ether }getPriceWithBonus(); // call
        return var_c.length;
    }
}