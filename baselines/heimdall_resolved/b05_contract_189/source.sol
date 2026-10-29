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
    bytes32 store_b;
    bytes32 store_a;
    
    event onTokenPurchase(address, uint256, uint256, address);
    
    /// @custom:selector    0x725da7b4
    /// @custom:signature   withdrawMicroDivs() public
    function withdrawMicroDivs() public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x5fc2cb39
    /// @custom:signature   buyTokensWithProperEvent(address arg0, uint8 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["bool", "uint8", "bytes1", "int8"]
    function buyTokensWithProperEvent(address arg0, uint8 arg1) public payable {
        address var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(arg0);
        uint256 var_g = 0;
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: msg.value }Unresolved_627aa6d2(var_b); // call
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: var_g ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        emit onTokenPurchase(address(msg.sender), address(arg0), msg.value, var_f.length - var_f.length);
    }
}