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
    uint256 public constant KYBER_ETHER_ADDRESS = 1364068194842176056990105843868530818345537040110;
    uint256 public constant BANCOR_ETHER_ADDRESS = 1099038228979255526199648566126047870669894247189;
    
    address public bancorConverter;
    address public bntTokenAddress;
    address public daiTokenAddress;
    address public daiBntTokenAddress;
    address public kyberNetworkProxy;
    
    
    /// @custom:selector    0x25d89026
    /// @custom:signature   getRateFromBancor(address arg0, address arg1, uint256 arg2) public returns (bytes memory)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function getRateFromBancor(address arg0, address arg1, uint256 arg2) public returns (bytes memory) {
        address var_b = address(arg0);
        require(address(bancorConverter).code.length);
        (bool success, bytes memory ret0) = address(bancorConverter).{ value: 0 ether }Unresolved_1e1401f8(var_b); // call
        require(!ret0.length < 0x40);
        return abi.encodePacked(var_e.length, var_h);
    }
    
    /// @custom:selector    0x2d23102d
    /// @custom:signature   getRateFromKyber(address arg0, address arg1, uint256 arg2) public returns (bytes memory)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function getRateFromKyber(address arg0, address arg1, uint256 arg2) public returns (bytes memory) {
        address var_b = address(arg0);
        require(address(kyberNetworkProxy).code.length);
        (bool success, bytes memory ret0) = address(kyberNetworkProxy).{ value: 0 ether }Unresolved_809a9e55(var_b); // call
        require(!ret0.length < 0x40);
        return abi.encodePacked(var_e.length, var_h);
    }
}