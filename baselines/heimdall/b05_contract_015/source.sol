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
    string public unresolved_95d89b41;
    uint256 public unresolved_55dc288a;
    mapping(bytes32 => bytes32) storage_map_e;
    string public unresolved_06fdde03;
    uint256 public unresolved_18160ddd;
    address public unresolved_8da5cb5b;
    address public unresolved_d4ee1d90;
    bool public unresolved_313ce567;
    uint256 public unresolved_d22bc441;
    mapping(bytes32 => bytes32) storage_map_c;
    bool public unresolved_071a33e9;
    uint256 public unresolved_8933d582;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    event Event_8be0079c();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 > 0);
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_c[var_a] + arg1) < storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        var_d = address(arg0);
        storage_map_e[var_d] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 > 0);
        require(!arg0 > (address(this).balance));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(arg0);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_c[var_a] + arg2) < storage_map_c[var_a]);
        var_a = address(arg1);
        storage_map_c[var_a] = storage_map_c[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x01447eba
    /// @custom:signature   Unresolved_01447eba() public
    function Unresolved_01447eba() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_071a33e9 = (0 * 0x01) | (uint248(unresolved_071a33e9));
    }
    
    /// @custom:selector    0x349c1ee3
    /// @custom:signature   Unresolved_349c1ee3() public
    function Unresolved_349c1ee3() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_071a33e9 = (0x01 * 0x01) | (uint248(unresolved_071a33e9));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x037c99b0
    /// @custom:signature   Unresolved_037c99b0(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_037c99b0(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8933d582 = arg1;
        unresolved_55dc288a = arg0;
    }
    
    /// @custom:selector    0x6a61e5fc
    /// @custom:signature   Unresolved_6a61e5fc(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6a61e5fc(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_d22bc441 = arg0;
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(unresolved_8da5cb5b / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   Unresolved_79ba5097() public
    function Unresolved_79ba5097() public {
        require(address(msg.sender) == (address(unresolved_d4ee1d90 / 0x01)));
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(unresolved_d4ee1d90 / 0x01));
        unresolved_8da5cb5b = (address(unresolved_d4ee1d90 / 0x01) * 0x01) | (uint96(unresolved_8da5cb5b));
        unresolved_d4ee1d90 = 0 | (uint96(unresolved_d4ee1d90));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_c[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_d4ee1d90 = (address(arg0) * 0x01) | (uint96(unresolved_d4ee1d90));
    }
}