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
    string public constant unresolved_06fdde03 = "Digital Humanity Token";
    string public constant unresolved_95d89b41 = "DHT";
    
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public unresolved_18160ddd;
    address public unresolved_fa47b8e6;
    uint256 public unresolved_e10cc836;
    uint256 public unresolved_7da6ffba;
    address public unresolved_ac76260e;
    uint256 public unresolved_21b1f5d5;
    uint256 public unresolved_425ef709;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        address var_a = msg.sender;
        require(!arg0 > storage_map_a[var_a]);
        var_a = msg.sender;
        if (!arg0 > storage_map_a[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x1f8e6fb3
    /// @custom:signature   Unresolved_1f8e6fb3(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_1f8e6fb3(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        require(address(arg0));
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(address(arg1));
        address var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xa815119d
    /// @custom:signature   Unresolved_a815119d(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a815119d(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x46ff7eac
    /// @custom:signature   Unresolved_46ff7eac(uint256 arg0) public payable returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_46ff7eac(uint256 arg0) public payable returns (bool) {
        var_a = address(this);
        storage_map_a[var_a] = arg0;
        emit Event_8c5be1e5(msg.sender, address(this), arg0);
        (bool success, bytes memory ret0) = address(this).transfer(arg0);
        return success;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xfa89401a
    /// @custom:signature   Unresolved_fa89401a(address arg0) public payable returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fa89401a(address arg0) public payable returns (bool) {
        require(0 < address(this).balance);
        address var_a = address(arg0);
        require(!block.timestamp > ((unresolved_e10cc836 * 0x015180) + unresolved_425ef709));
        require(block.timestamp > ((unresolved_e10cc836 * 0x015180) + unresolved_425ef709));
        require(storage_map_a[var_a] > 0);
        require(storage_map_a[var_a] > 0);
        var_a = address(arg0);
        require(!storage_map_a[var_a] > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - storage_map_a[var_a];
        var_a = address(unresolved_fa47b8e6);
        require(!(storage_map_a[var_a] + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(unresolved_fa47b8e6);
        storage_map_a[var_a] = storage_map_a[var_a] + storage_map_a[var_a];
        var_a = address(arg0);
        storage_map_a[var_a] = 0;
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a];
        emit Event_8c5be1e5(msg.sender, address(arg0), storage_map_a[var_a]);
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_a[var_a]);
        return 0x01;
        require(unresolved_7da6ffba < unresolved_21b1f5d5);
    }
}