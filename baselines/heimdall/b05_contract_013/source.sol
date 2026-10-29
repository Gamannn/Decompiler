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
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x4ce3445a
    /// @custom:signature   Unresolved_4ce3445a(address arg0, uint256 arg1) public payable returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4ce3445a(address arg0, uint256 arg1) public payable returns (address) {
        require(!arg1 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg1)) / 0x20) * 0x20));
        require(!bytes1(var_a.length));
        assembly { addr := create(0, var_a, (0x20 + ((var_a.length + (0x20 + (0x20 + (0x20 + (0x01e0 + var_a))))) - (bytes1(var_a.length)))) - var_a) }
        require(240);
        return address(240);
    }
}