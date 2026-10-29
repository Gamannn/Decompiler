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
    uint256 public getBalance;
    address public getInvestor;
    mapping(bytes32 => bytes32) storage_map_b;
    
    
    /// @custom:selector    0x66b3f6bf
    /// @custom:signature   invested(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function invested(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x7de14129
    /// @custom:signature   approveInvestor(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function approveInvestor(address arg0) public {
        require(msg.sender == (address(getInvestor)));
        getInvestor = (address(arg0)) | (uint96(getInvestor));
    }
    
    /// @custom:selector    0x8aac1362
    /// @custom:signature   atBlock(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function atBlock(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0xe8d0ed31
    /// @custom:signature   sendInvestor(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function sendInvestor(address arg0, uint256 arg1) public payable {
        require(msg.sender == (address(getInvestor)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        getBalance = getBalance - arg1;
    }
}