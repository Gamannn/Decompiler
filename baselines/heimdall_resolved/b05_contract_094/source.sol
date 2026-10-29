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
    
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        require(address(this).balance > 0);
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x41c0e1b5
    /// @custom:signature   kill() public
    function kill() public {
        if (!(address(msg.sender)) == (address(store_a / 0x01))) {
            selfdestruct(address(store_a / 0x01));
        }
    }
    
    /// @custom:selector    0x56131736
    /// @custom:signature   wcf(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function wcf(address arg0, uint256 arg1) public payable {
        require(address(msg.sender) == (address(store_a / 0x01)));
        uint256 var_c = arg1;
        (bool success, bytes memory ret0) = address(arg0).{ value: msg.value }Unresolved_6898f82b(var_c); // call
        require(address(this).balance > (address(this).balance));
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
}