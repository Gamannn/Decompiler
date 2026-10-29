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
    
    event Event_d4783d8b();
    
    /// @custom:selector    0x0859a8bc
    /// @custom:signature   Unresolved_0859a8bc(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_0859a8bc(uint256 arg0) public view {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        if (!var_a.length) {
            emit Event_d4783d8b(address(msg.sender), (0x20 + (0x20 + var_a)) - var_a, msg.value, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_h));
            emit Event_d4783d8b(address(msg.sender), (0x20 + (0x20 + var_a)) - var_a, msg.value, var_a.length);
        }
    }
    
    /// @custom:selector    0x853828b6
    /// @custom:signature   Unresolved_853828b6() public
    function Unresolved_853828b6() public {
        require(!((!(((address(msg.sender)) == (address((((store_a / 0x01))))))))), "Only owner can call this function.");
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(!((!(((address(msg.sender)) == (address((((store_a / 0x01))))))))), "Only owner can call this function.");
        store_a = (address(arg0) * 0x01) | (uint96(store_a));
    }
}