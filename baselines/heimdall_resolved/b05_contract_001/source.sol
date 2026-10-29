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
    address public beneficiary;
    address public theENS;
    uint256 public namekeyfee;
    uint256 public namefee;
    uint256 public topicfee;
    address public defaultResolver;
    uint256 public myRootNode;
    
    event TopicRegistered(string, address);
    event LabelRegistered(string, address);
    
    /// @custom:selector    0x1ca19337
    /// @custom:signature   setNameKeyFee(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setNameKeyFee(uint256 arg0) public {
        require(msg.sender == (address(beneficiary)));
        namekeyfee = arg0;
    }
    
    /// @custom:selector    0xd1f1321c
    /// @custom:signature   Unresolved_d1f1321c(uint256 arg0, address arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d1f1321c(uint256 arg0, address arg1) public payable {
        require(!arg0 > 0x0100000000);
        require(!msg.value < namefee);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_j = keccak256(var_c);
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).Unresolved_02571be3(var_j); // staticcall
        require(!ret0.length < 0x20);
        require(!address(var_a.length));
        require(!address(var_a.length));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_m = myRootNode;
        var_n = keccak256(var_c);
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).{ value: 0 ether }Unresolved_06ab5923(var_m, var_n); // call
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_s = keccak256(var_c);
        require(address(defaultResolver).code.length);
        (bool success, bytes memory ret0) = address(defaultResolver).{ value: 0 ether }Unresolved_d5fa2b00(var_s); // call
        var_s = myRootNode;
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).{ value: 0 ether }Unresolved_06ab5923(var_s); // call
        emit LabelRegistered(address(arg1), (0x20 + var_a) - var_a, (arg0));
    }
    
    /// @custom:selector    0xa443fcb8
    /// @custom:signature   setTopicFee(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTopicFee(uint256 arg0) public {
        require(msg.sender == (address(beneficiary)));
        topicfee = arg0;
    }
    
    /// @custom:selector    0x428201f5
    /// @custom:signature   Unresolved_428201f5(uint256 arg0, address arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_428201f5(uint256 arg0, address arg1) public payable {
        require(!arg0 > 0x0100000000);
        require(!msg.value < topicfee);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_j = keccak256(var_c);
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).Unresolved_02571be3(var_j); // staticcall
        require(!ret0.length < 0x20);
        require(!address(var_a.length));
        require(!address(var_a.length));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_m = myRootNode;
        var_n = keccak256(var_c);
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).{ value: 0 ether }Unresolved_06ab5923(var_m, var_n); // call
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_s = keccak256(var_c);
        require(address(defaultResolver).code.length);
        (bool success, bytes memory ret0) = address(defaultResolver).{ value: 0 ether }Unresolved_d5fa2b00(var_s); // call
        var_s = myRootNode;
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).{ value: 0 ether }Unresolved_06ab5923(var_s); // call
        emit TopicRegistered(address(arg1), (0x20 + var_a) - var_a, (arg0));
    }
    
    /// @custom:selector    0x4e543b26
    /// @custom:signature   setResolver(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setResolver(address arg0) public {
        require(msg.sender == (address(beneficiary)));
        defaultResolver = (address(arg0)) | (uint96(defaultResolver));
    }
    
    /// @custom:selector    0x22270644
    /// @custom:signature   changeDomainOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeDomainOwner(address arg0) public {
        require(msg.sender == (address(beneficiary)));
        var_b = myRootNode;
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).{ value: 0 ether }Unresolved_5b0fc9c3(var_b); // call
    }
    
    /// @custom:selector    0x90ec71bd
    /// @custom:signature   sweepEther() public
    function sweepEther() public {
        (bool success, bytes memory ret0) = address(beneficiary).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xdc070657
    /// @custom:signature   changeBeneficiary(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeBeneficiary(address arg0) public {
        require(msg.sender == (address(beneficiary)));
        beneficiary = (address(arg0)) | (uint96(beneficiary));
    }
    
    /// @custom:selector    0x2bf7a930
    /// @custom:signature   Unresolved_2bf7a930(uint256 arg0, uint256 arg1, uint256 arg2, address arg3) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2bf7a930(uint256 arg0, uint256 arg1, uint256 arg2, address arg3) public payable {
        require(!arg0 > 0x0100000000);
        require(!msg.value < namekeyfee);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_j = keccak256(var_c);
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).Unresolved_02571be3(var_j); // staticcall
        require(!ret0.length < 0x20);
        require(!address(var_a.length));
        require(!address(var_a.length));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_m = myRootNode;
        var_n = keccak256(var_c);
        require(address(theENS).code.length);
        (bool success, bytes memory ret0) = address(theENS).{ value: 0 ether }Unresolved_06ab5923(var_m, var_n); // call
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_s = keccak256(var_c);
        require(address(defaultResolver).code.length);
        (bool success, bytes memory ret0) = address(defaultResolver).{ value: 0 ether }Unresolved_d5fa2b00(var_s); // call
    }
    
    /// @custom:selector    0x9f58c2a1
    /// @custom:signature   setNameFee(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setNameFee(uint256 arg0) public {
        require(msg.sender == (address(beneficiary)));
        namefee = arg0;
    }
    
    /// @custom:selector    0x1be19560
    /// @custom:signature   sweepToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function sweepToken(address arg0) public {
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = address(beneficiary);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
}