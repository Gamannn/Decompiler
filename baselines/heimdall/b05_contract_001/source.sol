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
    address public unresolved_38af3eed;
    address public unresolved_30cbcd85;
    uint256 public unresolved_7d530aca;
    uint256 public unresolved_7fe636ce;
    uint256 public unresolved_cfe6766b;
    address public unresolved_828eab0e;
    uint256 public unresolved_f935514a;
    
    event Event_ce5a27da();
    event Event_284d6808();
    
    /// @custom:selector    0x1ca19337
    /// @custom:signature   Unresolved_1ca19337(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_1ca19337(uint256 arg0) public {
        require(msg.sender == (address(unresolved_38af3eed)));
        unresolved_7d530aca = arg0;
    }
    
    /// @custom:selector    0xd1f1321c
    /// @custom:signature   Unresolved_d1f1321c(uint256 arg0, address arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d1f1321c(uint256 arg0, address arg1) public payable {
        require(!arg0 > 0x0100000000);
        require(!msg.value < unresolved_7fe636ce);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_j = keccak256(var_c);
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).Unresolved_02571be3(var_j); // staticcall
        require(!ret0.length < 0x20);
        require(!address(var_a.length));
        require(!address(var_a.length));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_m = unresolved_f935514a;
        var_n = keccak256(var_c);
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).{ value: 0 ether }Unresolved_06ab5923(var_m, var_n); // call
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_s = keccak256(var_c);
        require(address(unresolved_828eab0e).code.length);
        (bool success, bytes memory ret0) = address(unresolved_828eab0e).{ value: 0 ether }Unresolved_d5fa2b00(var_s); // call
        var_s = unresolved_f935514a;
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).{ value: 0 ether }Unresolved_06ab5923(var_s); // call
        emit Event_284d6808(address(arg1), (0x20 + var_a) - var_a, (arg0));
    }
    
    /// @custom:selector    0xa443fcb8
    /// @custom:signature   Unresolved_a443fcb8(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a443fcb8(uint256 arg0) public {
        require(msg.sender == (address(unresolved_38af3eed)));
        unresolved_cfe6766b = arg0;
    }
    
    /// @custom:selector    0x428201f5
    /// @custom:signature   Unresolved_428201f5(uint256 arg0, address arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_428201f5(uint256 arg0, address arg1) public payable {
        require(!arg0 > 0x0100000000);
        require(!msg.value < unresolved_cfe6766b);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_j = keccak256(var_c);
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).Unresolved_02571be3(var_j); // staticcall
        require(!ret0.length < 0x20);
        require(!address(var_a.length));
        require(!address(var_a.length));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_m = unresolved_f935514a;
        var_n = keccak256(var_c);
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).{ value: 0 ether }Unresolved_06ab5923(var_m, var_n); // call
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_s = keccak256(var_c);
        require(address(unresolved_828eab0e).code.length);
        (bool success, bytes memory ret0) = address(unresolved_828eab0e).{ value: 0 ether }Unresolved_d5fa2b00(var_s); // call
        var_s = unresolved_f935514a;
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).{ value: 0 ether }Unresolved_06ab5923(var_s); // call
        emit Event_ce5a27da(address(arg1), (0x20 + var_a) - var_a, (arg0));
    }
    
    /// @custom:selector    0x4e543b26
    /// @custom:signature   Unresolved_4e543b26(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4e543b26(address arg0) public {
        require(msg.sender == (address(unresolved_38af3eed)));
        unresolved_828eab0e = (address(arg0)) | (uint96(unresolved_828eab0e));
    }
    
    /// @custom:selector    0x22270644
    /// @custom:signature   Unresolved_22270644(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_22270644(address arg0) public {
        require(msg.sender == (address(unresolved_38af3eed)));
        var_b = unresolved_f935514a;
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).{ value: 0 ether }Unresolved_5b0fc9c3(var_b); // call
    }
    
    /// @custom:selector    0x90ec71bd
    /// @custom:signature   Unresolved_90ec71bd() public
    function Unresolved_90ec71bd() public {
        (bool success, bytes memory ret0) = address(unresolved_38af3eed).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xdc070657
    /// @custom:signature   Unresolved_dc070657(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dc070657(address arg0) public {
        require(msg.sender == (address(unresolved_38af3eed)));
        unresolved_38af3eed = (address(arg0)) | (uint96(unresolved_38af3eed));
    }
    
    /// @custom:selector    0x2bf7a930
    /// @custom:signature   Unresolved_2bf7a930(uint256 arg0, uint256 arg1, uint256 arg2, address arg3) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2bf7a930(uint256 arg0, uint256 arg1, uint256 arg2, address arg3) public payable {
        require(!arg0 > 0x0100000000);
        require(!msg.value < unresolved_7d530aca);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        var_c = msg.data[36:36];
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_a = ((0x20 + var_a) + var_a.length) + 0x60;
        var_j = keccak256(var_c);
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).Unresolved_02571be3(var_j); // staticcall
        require(!ret0.length < 0x20);
        require(!address(var_a.length));
        require(!address(var_a.length));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_m = unresolved_f935514a;
        var_n = keccak256(var_c);
        require(address(unresolved_30cbcd85).code.length);
        (bool success, bytes memory ret0) = address(unresolved_30cbcd85).{ value: 0 ether }Unresolved_06ab5923(var_m, var_n); // call
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        var_a = (0x20 + var_a) + var_a.length;
        var_s = keccak256(var_c);
        require(address(unresolved_828eab0e).code.length);
        (bool success, bytes memory ret0) = address(unresolved_828eab0e).{ value: 0 ether }Unresolved_d5fa2b00(var_s); // call
    }
    
    /// @custom:selector    0x9f58c2a1
    /// @custom:signature   Unresolved_9f58c2a1(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_9f58c2a1(uint256 arg0) public {
        require(msg.sender == (address(unresolved_38af3eed)));
        unresolved_7fe636ce = arg0;
    }
    
    /// @custom:selector    0x1be19560
    /// @custom:signature   Unresolved_1be19560(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1be19560(address arg0) public {
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = address(unresolved_38af3eed);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
}