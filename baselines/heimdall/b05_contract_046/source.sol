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
    address public unresolved_55a373d6;
    uint256 public unresolved_7ff9b596;
    address public unresolved_02d05d3f;
    uint256 public unresolved_29dcb0cf;
    
    
    /// @custom:selector    0x63bd1d4a
    /// @custom:signature   Unresolved_63bd1d4a() public
    function Unresolved_63bd1d4a() public {
        (bool success, bytes memory ret0) = address(unresolved_02d05d3f / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xec8ac4d8
    /// @custom:signature   Unresolved_ec8ac4d8(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_ec8ac4d8(address arg0) public payable {
        require(!block.timestamp < unresolved_29dcb0cf);
        require(!unresolved_7ff9b596 > 0);
        require(unresolved_7ff9b596);
        address var_b = address(arg0);
        require(address(unresolved_55a373d6 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_55a373d6 / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_d.length);
        require(unresolved_7ff9b596 > 0);
    }
    
    /// @custom:selector    0x195199f6
    /// @custom:signature   Unresolved_195199f6(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_195199f6(uint256 arg0) public {
        if (!(address(msg.sender)) == (address(unresolved_02d05d3f / 0x01))) {
            unresolved_29dcb0cf = arg0;
        }
    }
    
    /// @custom:selector    0x91b7f5ed
    /// @custom:signature   Unresolved_91b7f5ed(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_91b7f5ed(uint256 arg0) public {
        if (!(address(msg.sender)) == (address(unresolved_02d05d3f / 0x01))) {
            unresolved_7ff9b596 = arg0;
        }
    }
}