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
    address public unresolved_521eb273;
    address public unresolved_1eb9e467;
    address public unresolved_8da5cb5b;
    
    
    /// @custom:selector    0x1e1758f8
    /// @custom:signature   Unresolved_1e1758f8(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1e1758f8(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_1eb9e467 = (address(arg0) * 0x01) | (uint96(unresolved_1eb9e467));
    }
    
    /// @custom:selector    0x95de8674
    /// @custom:signature   Unresolved_95de8674(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_95de8674(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3) public payable {
        var_a = var_a + (0x20 + (((0x1f + (arg3)) / 0x20) * 0x20));
        assembly { addr := create(0, var_a, (0x1a81 + var_a) - var_a) }
        require(240);
        require(address(unresolved_1eb9e467 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_1eb9e467 / 0x01).{ value: 0 ether }Unresolved_13faede6(var_g); // call
        require(!ret0.length < 0x20);
        require(msg.value < var_a.length);
        (bool success, bytes memory ret0) = address(unresolved_521eb273 / 0x01).transfer(msg.value);
        require(!bytes1(var_a.length));
        require(!bytes1(var_a.length));
        require(address(240).code.length);
        require(!bytes1(var_a.length));
        require(!bytes1(var_a.length));
        require(address(240).code.length);
    }
    
    /// @custom:selector    0xdeaa59df
    /// @custom:signature   Unresolved_deaa59df(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_deaa59df(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_521eb273 = (address(arg0) * 0x01) | (uint96(unresolved_521eb273));
    }
    
    /// @custom:selector    0x13af4035
    /// @custom:signature   Unresolved_13af4035(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_13af4035(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
}