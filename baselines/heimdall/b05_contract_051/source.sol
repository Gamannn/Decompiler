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
    address public unresolved_a44026a3;
    mapping(bytes32 => bytes32) storage_map_g;
    address public unresolved_9b089d55;
    address public unresolved_d5d3b309;
    address public unresolved_7b103999;
    address public unresolved_159b523b;
    address public unresolved_903e4fc3;
    address public unresolved_d08c96fc;
    address public unresolved_74fa0a63;
    mapping(bytes32 => bytes32) storage_map_c;
    address public unresolved_365ceb39;
    mapping(bytes32 => bytes32) storage_map_m;
    address public unresolved_bbf646c2;
    
    event Event_b024cc55();
    event Event_46ae78bc();
    event Event_3a4ef6ab();
    event Event_1f12789b();
    event Event_f229c56f();
    event Event_f055b026();
    event Event_c6bb54d9();
    event Event_ea5cde82();
    
    /// @custom:selector    0x59999b41
    /// @custom:signature   Unresolved_59999b41(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_59999b41(address arg0) public {
        require(address(msg.sender) == (address(unresolved_d5d3b309 / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(unresolved_159b523b / 0x01)), "Not admin address");
        address var_f = address(arg0);
        require((bytes1(storage_map_c[var_f] / 0x01)) == 0);
        require(!(address(arg0)) == (address(unresolved_bbf646c2 / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!(ret0.length < 0x20), "Transfer failed");
        require(var_c.length, "Transfer failed");
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x12320591
    /// @custom:signature   Unresolved_12320591(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_12320591(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).Unresolved_8da5cb5b(var_b); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(unresolved_7b103999 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7b103999 / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        var_d = 0x10;
        require(!arg2 > 0);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_b = address(this);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_17bfdfbc(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = var_c.length;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_0e752702(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        emit Event_f055b026(address(arg0), address(arg1), var_c.length);
        var_b = address(this);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_17bfdfbc(var_b, var_d); // call
        require(!ret0.length < 0x20);
        require(!(address(this).balance) == (address(this).balance));
        emit Event_f055b026(address(arg0), address(arg1), var_c.length);
    }
    
    /// @custom:selector    0x74f28997
    /// @custom:signature   Unresolved_74f28997(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_74f28997(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender) == (address(unresolved_d5d3b309 / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(unresolved_159b523b / 0x01)), "Not admin address");
        require(!arg2 > 0);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length < arg2);
        var_b = var_c.length;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_a0712d68(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        emit Event_c6bb54d9(address(arg0), address(arg1), var_c.length);
        require(!(address(this).balance) < arg2);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: address(this).balance }Unresolved_1249c58b(var_b); // call
        require(!(address(this).balance) == (address(this).balance));
        emit Event_c6bb54d9(address(arg0), address(arg1), address(this).balance);
    }
    
    /// @custom:selector    0xede4edd0
    /// @custom:signature   Unresolved_ede4edd0(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_ede4edd0(address arg0) public {
        require(address(msg.sender) == (address(unresolved_d5d3b309 / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(unresolved_159b523b / 0x01)), "Not admin address");
        var_b = address(arg0);
        require(address(unresolved_365ceb39 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_365ceb39 / 0x01).{ value: 0 ether }Unresolved_ede4edd0(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x8f601f66
    /// @custom:signature   Unresolved_8f601f66(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8f601f66(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x0b066dbb
    /// @custom:signature   Unresolved_0b066dbb(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_0b066dbb(address arg0, address arg1, uint256 arg2) public {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).Unresolved_8da5cb5b(var_b); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(unresolved_7b103999 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7b103999 / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_852a12e3(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        var_b = address(msg.sender);
        uint256 var_d = arg2;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        emit Event_ea5cde82(address(arg0), address(arg1), arg2);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_852a12e3(var_b, var_d); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        require(!(address(this).balance) == (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg2);
        emit Event_ea5cde82(address(arg0), address(arg1), arg2);
    }
    
    /// @custom:selector    0xfb0f97a8
    /// @custom:signature   Unresolved_fb0f97a8(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_fb0f97a8(address arg0, address arg1, uint256 arg2) public payable {
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!(ret0.length < 0x20), "Not enough tkn to deposit");
        require(var_e.length, "Not enough tkn to deposit");
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_a0712d68(var_b); // call
        require(!ret0.length < 0x20);
        require(var_e.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_e.length == var_e.length);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_bd6d894d(var_b); // call
        require(!(ret0.length < 0x20), "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!((0 + (var_e.length / 0x02)) < 0), "math-not-safe");
        require(var_e.length, "math-not-safe");
        require(var_e.length == 0, "math-not-safe");
        require(var_e.length == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!(0x06f05b59d3b20000 < 0), "math-not-safe");
        require(0x0de0b6b3a7640000, "math-not-safe");
        require(!(0 > arg2), "math-not-safe");
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + (((0 + (var_e.length / 0x02)) / var_e.length) - 0x01);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + (((0 + (var_e.length / 0x02)) / var_e.length) - 0x01);
        emit Event_b024cc55(address(arg0), address(arg1), arg2);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + ((0 + (var_e.length / 0x02)) / var_e.length);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + ((0 + (var_e.length / 0x02)) / var_e.length);
        emit Event_b024cc55(address(arg0), address(arg1), arg2);
        require(var_e.length, "math-not-safe");
        require(((((0 + (var_e.length / 0x02)) / var_e.length) * var_e.length) / var_e.length) == ((0 + (var_e.length / 0x02)) / var_e.length), "math-not-safe");
        require(0x02, "math-not-safe");
        var_b = (0x20 + (0x04 + var_e)) - (0x04 + var_e);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: msg.value }Unresolved_1249c58b(var_b); // call
        require(!(address(this).balance) == (address(this).balance));
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_bd6d894d(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x7cc4fc05
    /// @custom:signature   Unresolved_7cc4fc05(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7cc4fc05(uint256 arg0) public {
        require(!arg0 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (0x20 * (arg0)));
        require(address(msg.sender) == (address(unresolved_d5d3b309 / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(unresolved_159b523b / 0x01)), "Not admin address");
        var_e = (0x20 + (0x04 + var_a)) - (0x04 + var_a);
        require(!0 < (0x20 * var_a.length));
        require(address(unresolved_365ceb39 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_365ceb39 / 0x01).{ value: 0 ether }Unresolved_c2998238(var_e); // call
        var_a = var_a + (uint248(ret0.length + 0x1f));
        require(!ret0.length < 0x20);
        require(!var_a.length > 0x0100000000);
        require(!((var_a.length + var_a) + 0x20) > (var_a + ret0.length));
        require(!(var_h > 0x0100000000) | (((var_a.length + var_a) + 0x20) + (var_h * 0x20) > (var_a + ret0.length)));
    }
    
    /// @custom:selector    0x5811f0bf
    /// @custom:signature   Unresolved_5811f0bf(address arg0, uint256 arg1, address arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_5811f0bf(address arg0, uint256 arg1, address arg2) public {
        require(address(msg.sender) == (address(unresolved_d5d3b309 / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(unresolved_159b523b / 0x01)), "Not admin address");
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_dd62ed3e(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!arg1 > var_c.length);
        var_b = address(arg2);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_095ea7b3(var_b); // call
    }
    
    /// @custom:selector    0x4aa9fc1a
    /// @custom:signature   Unresolved_4aa9fc1a(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_4aa9fc1a(address arg0, address arg1, uint256 arg2) public {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).Unresolved_8da5cb5b(var_b); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(unresolved_7b103999 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7b103999 / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_c5ebeaec(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        var_b = address(msg.sender);
        uint256 var_d = arg2;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        emit Event_1f12789b(address(arg0), address(arg1), arg2);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_c5ebeaec(var_b, var_d); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        require(!(address(this).balance) == (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg2);
        emit Event_1f12789b(address(arg0), address(arg1), arg2);
    }
    
    /// @custom:selector    0x558c3b2f
    /// @custom:signature   Unresolved_558c3b2f(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_558c3b2f(address arg0, uint256 arg1) public {
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!(ret0.length < 0x20), "Nothing to deposit");
        require(var_e.length, "Nothing to deposit");
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        emit Event_3a4ef6ab(address(arg0), arg1);
    }
    
    /// @custom:selector    0x8e77b641
    /// @custom:signature   Unresolved_8e77b641(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_8e77b641(address arg0, uint256 arg1) public {
        var_a = address(arg0);
        require(!storage_map_m[var_a] == 0);
        var_a = address(arg0);
        require(arg1 < storage_map_m[var_a]);
        address var_d = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_d); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - arg1;
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - arg1;
        emit Event_f229c56f(address(arg0), arg1);
        var_a = address(arg0);
        var_d = address(msg.sender);
        var_e = storage_map_m[var_a];
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_d, var_e); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - storage_map_m[var_a];
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - storage_map_m[var_a];
        emit Event_f229c56f(address(arg0), storage_map_m[var_a]);
    }
    
    /// @custom:selector    0x05e9d9f2
    /// @custom:signature   Unresolved_05e9d9f2(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_05e9d9f2(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).Unresolved_8da5cb5b(var_b); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(unresolved_7b103999 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7b103999 / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length < arg2);
        var_b = var_c.length;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_a0712d68(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        emit Event_c6bb54d9(address(arg0), address(arg1), var_c.length);
        require(!(address(this).balance) < arg2);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: address(this).balance }Unresolved_1249c58b(var_b); // call
        require(!(address(this).balance == (address(this).balance)), "not-user-wallet");
        emit Event_c6bb54d9(address(arg0), address(arg1), address(this).balance);
    }
    
    /// @custom:selector    0x0a165869
    /// @custom:signature   Unresolved_0a165869(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0a165869(address arg0) public {
        require(address(msg.sender) == (address(unresolved_d5d3b309 / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(unresolved_159b523b / 0x01)), "Not admin address");
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!(ret0.length < 0x20), "SafeMath: subtraction overflow");
        address var_f = address(arg0);
        require(!(storage_map_c[var_f] > var_c.length), "SafeMath: subtraction overflow");
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!(ret0.length < 0x20), "CToken Transfer failed");
        require(var_c.length, "CToken Transfer failed");
    }
    
    /// @custom:selector    0xe9403256
    /// @custom:signature   Unresolved_e9403256(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e9403256(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x01e33667
    /// @custom:signature   Unresolved_01e33667(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_01e33667(address arg0, address arg1, uint256 arg2) public {
        var_a = address(arg1);
        require(!storage_map_m[var_a] == 0);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_bd6d894d(var_d); // call
        require(!(ret0.length < 0x20), "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!((0 + (var_e.length / 0x02)) < 0), "math-not-safe");
        require(var_e.length, "math-not-safe");
        var_a = address(arg1);
        require(!(((0 + (var_e.length / 0x02)) / var_e.length) > storage_map_m[var_a]), "math-not-safe");
        var_a = address(arg1);
        require(var_e.length == 0, "math-not-safe");
        require(var_e.length == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!(0x06f05b59d3b20000 < 0), "math-not-safe");
        require(0x0de0b6b3a7640000);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_d = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_d); // staticcall
        require(!ret0.length < 0x20);
        var_d = 0;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_852a12e3(var_d); // call
        require(!ret0.length < 0x20);
        require(var_e.length == 0);
        var_d = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_d); // staticcall
        require(!ret0.length < 0x20);
        require(!var_e.length == var_e.length);
        var_d = address(msg.sender);
        uint256 var_f = 0;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_f ether }Unresolved_a9059cbb(var_d); // call
        require(!(ret0.length < 0x20), "not enough tkn to Transfer");
        require(var_e.length, "not enough tkn to Transfer");
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        uint256 var_i = 0;
        emit Event_46ae78bc(address(arg0), address(arg1), 0);
        var_f = 0x14;
        var_d = 0;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: var_i ether }Unresolved_852a12e3(var_d, var_f); // call
        require(!ret0.length < 0x20);
        require(var_e.length == 0);
        require(!(address(this).balance) == (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(0);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        var_i = 0;
        emit Event_46ae78bc(address(arg0), address(arg1), 0);
        var_f = 0x0d;
        var_g = 0x6d6174682d6e6f742d7361666500000000000000000000000000000000000000;
        require(var_e.length);
        require(address(arg0) == (address(unresolved_bbf646c2 / 0x01)));
        var_d = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_d, var_f); // staticcall
        require(!ret0.length < 0x20);
        var_d = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: var_i ether }Unresolved_852a12e3(var_d, var_f); // call
        require(!ret0.length < 0x20);
        require(var_e.length == 0);
        var_d = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_d, var_f); // staticcall
        require(!ret0.length < 0x20);
        require(!var_e.length == var_e.length);
        var_d = address(msg.sender);
        var_f = arg2;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_i ether }Unresolved_a9059cbb(var_d, var_f, var_g); // call
        require(!(ret0.length < 0x20), "not enough tkn to Transfer");
        require(var_e.length, "not enough tkn to Transfer");
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - ((0 + (var_e.length / 0x02)) / var_e.length);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - ((0 + (var_e.length / 0x02)) / var_e.length);
        emit Event_46ae78bc(address(arg0), address(arg1), arg2);
        var_f = 0x14;
        var_d = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_852a12e3(var_d, var_f); // call
        require(!(ret0.length < 0x20), "something went wrong");
        require(var_e.length == 0, "something went wrong");
        require(!(address(this).balance == (address(this).balance)), "something went wrong");
    }
}