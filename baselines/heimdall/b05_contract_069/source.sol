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
    address public unresolved_6ad1fe02;
    address public unresolved_fc0c546a;
    address public unresolved_ca4b208b;
    
    
    /// @custom:selector    0xb622ab4a
    /// @custom:signature   Unresolved_b622ab4a(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_b622ab4a(uint32 arg0) public {
        require(address(unresolved_6ad1fe02));
        (bool success, bytes memory ret0) = address(unresolved_6ad1fe02).{ gas: gasleft() - 0x8796, value: address(this).balance }Unresolved_00000000(var_b); // call
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   Unresolved_a6f2ae3a() public
    function Unresolved_a6f2ae3a() public {
        require(address(unresolved_6ad1fe02));
        (bool success, bytes memory ret0) = address(unresolved_6ad1fe02).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xe086e5ec
    /// @custom:signature   Unresolved_e086e5ec() public
    function Unresolved_e086e5ec() public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_ca4b208b).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xb8f3b75d
    /// @custom:signature   Unresolved_b8f3b75d(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b8f3b75d(address arg0) public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        require(address(arg0));
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xfae4a213
    /// @custom:signature   Unresolved_fae4a213(address arg0, uint32 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint32", "bytes4", "int32"]
    function Unresolved_fae4a213(address arg0, uint32 arg1) public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        require(address(arg0));
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x8796, value: address(this).balance }Unresolved_00000000(var_b); // call
    }
    
    /// @custom:selector    0x89476069
    /// @custom:signature   Unresolved_89476069(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_89476069(address arg0) public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_a = 0;
        var_c = address(unresolved_ca4b208b);
        uint256 var_d = var_e.length;
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0x471efe66
    /// @custom:signature   Unresolved_471efe66(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_471efe66(address arg0, address arg1) public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        unresolved_6ad1fe02 = (uint96(unresolved_6ad1fe02)) | (address(arg0));
        unresolved_fc0c546a = (uint96(unresolved_fc0c546a)) | (address(arg1));
    }
}