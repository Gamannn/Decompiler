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
    address public unresolved_6e66f6e9;
    uint256 public unresolved_e4492fcd;
    address public unresolved_8da5cb5b;
    
    event Event_e842aea7();
    event Event_8be0079c();
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   Unresolved_83197ef0() public
    function Unresolved_83197ef0() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        selfdestruct(address(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x94679ce7
    /// @custom:signature   Unresolved_94679ce7(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_94679ce7(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_e4492fcd = (arg0 * 0x96) / 0x7d;
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(arg0 * 0x2386f26fc10000);
        emit Event_e842aea7(address(unresolved_8da5cb5b), arg0 * 0x2386f26fc10000, 0);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x06b091f9
    /// @custom:signature   Unresolved_06b091f9(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_06b091f9(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_b = address(unresolved_8da5cb5b);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
    }
}