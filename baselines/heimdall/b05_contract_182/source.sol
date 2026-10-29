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
    uint256 public unresolved_8620410b;
    address public unresolved_8da5cb5b;
    address public unresolved_9d76ea58;
    uint256 public unresolved_4b750334;
    
    event Event_069299dc();
    event Event_bd99bec5();
    event Event_8be0079c();
    
    /// @custom:selector    0x3610724e
    /// @custom:signature   Unresolved_3610724e(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3610724e(uint256 arg0) public {
        require(unresolved_8620410b);
        require(!(arg0 / unresolved_8620410b) == 0);
        require(arg0 / unresolved_8620410b);
        require(((arg0 / unresolved_8620410b) * 0x64) / (arg0 / unresolved_8620410b) == 0x64);
        require(!(address(this).balance) < ((arg0 / unresolved_8620410b) * 0x64));
        address var_b = address(msg.sender);
        require(address(unresolved_9d76ea58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9d76ea58 / 0x01).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_e.length);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg0 / unresolved_8620410b) * 0x64);
        emit Event_069299dc((arg0 / unresolved_8620410b) * 0x64, arg0);
    }
    
    /// @custom:selector    0xb603cd80
    /// @custom:signature   Unresolved_b603cd80() public
    function Unresolved_b603cd80() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(this);
        require(address(unresolved_9d76ea58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9d76ea58 / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(unresolved_9d76ea58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9d76ea58 / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        selfdestruct(address(unresolved_8da5cb5b / 0x01));
    }
    
    /// @custom:selector    0x1e010439
    /// @custom:signature   Unresolved_1e010439(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_1e010439(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0xfc6634b9
    /// @custom:signature   Unresolved_fc6634b9(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_fc6634b9(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_4b750334 = arg0;
    }
    
    /// @custom:selector    0x63ae8d6c
    /// @custom:signature   Unresolved_63ae8d6c(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_63ae8d6c(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8620410b = arg0;
    }
    
    /// @custom:selector    0x66829b16
    /// @custom:signature   Unresolved_66829b16(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_66829b16(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_9d76ea58 = (address(arg0) * 0x01) | (uint96(unresolved_9d76ea58));
    }
    
    /// @custom:selector    0xd3c9cc26
    /// @custom:signature   Unresolved_d3c9cc26(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d3c9cc26(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(msg.sender);
        require(address(unresolved_9d76ea58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9d76ea58 / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x9904e174
    /// @custom:signature   Unresolved_9904e174() public payable
    function Unresolved_9904e174() public payable {
        require(!msg.value == 0);
        require(msg.value);
        require(((msg.value * unresolved_4b750334) / msg.value) == unresolved_4b750334);
        require(0x64);
        address var_b = address(this);
        require(address(unresolved_9d76ea58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9d76ea58 / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length < ((msg.value * unresolved_4b750334) / 0x64));
        var_b = address(msg.sender);
        require(address(unresolved_9d76ea58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9d76ea58 / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        emit Event_bd99bec5(msg.value, (msg.value * unresolved_4b750334) / 0x64);
    }
}