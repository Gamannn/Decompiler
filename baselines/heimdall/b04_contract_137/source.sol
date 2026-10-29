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
    bytes public constant unresolved_d0e30db0 = ;
    
    bytes32 store_a;
    
    event Event_69ca02dd();
    event Event_4d6ce1e5();
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   Unresolved_12065fe0() public view returns (uint256)
    function Unresolved_12065fe0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xd0679d34
    /// @custom:signature   Unresolved_d0679d34(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d0679d34(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_69ca02dd(address(arg0), arg1);
    }
}