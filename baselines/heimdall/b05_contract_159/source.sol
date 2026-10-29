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
    uint256 public unresolved_12065fe0;
    address public unresolved_796c8902;
    mapping(bytes32 => bytes32) storage_map_b;
    
    
    /// @custom:selector    0x66b3f6bf
    /// @custom:signature   Unresolved_66b3f6bf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_66b3f6bf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x7de14129
    /// @custom:signature   Unresolved_7de14129(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7de14129(address arg0) public {
        require(msg.sender == (address(unresolved_796c8902)));
        unresolved_796c8902 = (address(arg0)) | (uint96(unresolved_796c8902));
    }
    
    /// @custom:selector    0x8aac1362
    /// @custom:signature   Unresolved_8aac1362(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8aac1362(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0xe8d0ed31
    /// @custom:signature   Unresolved_e8d0ed31(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e8d0ed31(address arg0, uint256 arg1) public payable {
        require(msg.sender == (address(unresolved_796c8902)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        unresolved_12065fe0 = unresolved_12065fe0 - arg1;
    }
}