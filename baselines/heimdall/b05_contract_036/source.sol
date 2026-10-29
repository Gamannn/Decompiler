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
    bool public unresolved_313ce567;
    mapping(bytes32 => bytes32) storage_map_g;
    uint256 public unresolved_fed0d2a1;
    string public unresolved_06fdde03;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_8620410b;
    uint256 public unresolved_4b750334;
    mapping(bytes32 => bytes32) storage_map_i;
    address public unresolved_8da5cb5b;
    string public unresolved_95d89b41;
    uint256 public unresolved_3121c7c0;
    
    event Event_cc16f5db();
    event Event_ddf252ad();
    event Event_48335238();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        unresolved_18160ddd = unresolved_18160ddd - arg0;
        emit Event_cc16f5db(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   Unresolved_a6f2ae3a() public payable
    function Unresolved_a6f2ae3a() public payable {
        require(unresolved_3121c7c0 > 0);
        require(unresolved_8620410b);
        require(address(msg.sender));
        address var_a = address(this);
        require(!storage_map_b[var_a] < ((msg.value * unresolved_3121c7c0) / unresolved_8620410b));
        var_a = address(msg.sender);
        require(storage_map_b[var_a] + ((msg.value * unresolved_3121c7c0) / unresolved_8620410b) > storage_map_b[var_a]);
        var_a = address(this);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(this);
        storage_map_b[var_a] = storage_map_b[var_a] - ((msg.value * unresolved_3121c7c0) / unresolved_8620410b);
        var_a = address(msg.sender);
        storage_map_b[var_a] = ((msg.value * unresolved_3121c7c0) / unresolved_8620410b) + storage_map_b[var_a];
        emit Event_ddf252ad(address(this), address(msg.sender), (msg.value * unresolved_3121c7c0) / unresolved_8620410b);
    }
    
    /// @custom:selector    0x887f6178
    /// @custom:signature   Unresolved_887f6178(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_887f6178(address arg0, uint256 arg1, uint256 arg2) public {
        uint256 var_a = var_a + ((0x20 * ((arg2 + 0x1f) / 0x20)) + 0x20);
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(var_a.length));
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x8796, value: arg1 }Unresolved_00000000(var_f); // call
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_b[var_a] + arg1) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + ((0x20 * ((arg2 + 0x1f) / 0x20)) + 0x20);
        var_d = address(arg0);
        storage_map_g[var_d] = arg1;
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_00000000(var_g); // call
        return 0x01;
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        unresolved_18160ddd = unresolved_18160ddd - arg1;
        emit Event_cc16f5db(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_b[var_a] + arg2) > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg1);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        storage_map_b[var_a] = arg2 + storage_map_b[var_a];
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x68cdafe6
    /// @custom:signature   Unresolved_68cdafe6(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_68cdafe6(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        address var_a = address(this);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_b[var_a] + arg1) > storage_map_b[var_a]);
        var_a = address(this);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(this);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        emit Event_ddf252ad(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   Unresolved_e4849b32(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4849b32(uint256 arg0) public {
        require(unresolved_fed0d2a1 > 0);
        require(unresolved_fed0d2a1);
        require(!(address(this).balance) < ((arg0 * unresolved_4b750334) / unresolved_fed0d2a1));
        require(address(this));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg0);
        var_a = address(this);
        require((storage_map_b[var_a] + arg0) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(this);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        var_a = address(this);
        storage_map_b[var_a] = arg0 + storage_map_b[var_a];
        emit Event_ddf252ad(address(msg.sender), address(this), arg0);
        require(unresolved_fed0d2a1);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg0 * unresolved_4b750334) / unresolved_fed0d2a1);
    }
    
    /// @custom:selector    0xe724529c
    /// @custom:signature   Unresolved_e724529c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e724529c(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 | (uint248(storage_map_b[var_a]));
        emit Event_48335238(address(arg0), arg1);
    }
    
    /// @custom:selector    0x9c250dd8
    /// @custom:signature   Unresolved_9c250dd8(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_9c250dd8(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xd8e86854
    /// @custom:signature   Unresolved_d8e86854(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_d8e86854(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_4b750334 = arg0;
        unresolved_fed0d2a1 = arg1;
        unresolved_8620410b = arg2;
        unresolved_3121c7c0 = arg3;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   Unresolved_b414d4b6(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b414d4b6(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_i[var_b]));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
}