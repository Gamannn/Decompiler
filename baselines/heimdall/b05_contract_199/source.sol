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
    string public constant unresolved_06fdde03 = "DRIVER ETHEREUM";
    uint256 public constant unresolved_313ce567 = 6;
    string public constant unresolved_95d89b41 = "DRETH";
    
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public unresolved_085a596d;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_9dfde201;
    address store_h;
    address public unresolved_8da5cb5b;
    bytes32 store_d;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x4ddd108a
    /// @custom:signature   Unresolved_4ddd108a() public view returns (uint256)
    function Unresolved_4ddd108a() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!msg.data.length < 0x44);
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        require(address(this) == (address(arg0)));
        var_a = address(arg0);
        require(!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        require(arg1);
        require(arg1);
        require(((unresolved_9dfde201 * arg1) / arg1) == unresolved_9dfde201);
        require(!(unresolved_9dfde201 * arg1) > address(this).balance);
        require(!unresolved_18160ddd > arg1);
        require(unresolved_18160ddd);
        require(!unresolved_18160ddd == arg1);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(unresolved_9dfde201 * arg1);
        return 0x01;
        require(unresolved_18160ddd);
        unresolved_9dfde201 = address(this).balance / unresolved_18160ddd;
        require(address(this).balance / unresolved_18160ddd);
        require(address(this).balance / unresolved_18160ddd);
        require((0x66 * (address(this).balance / unresolved_18160ddd)) / (address(this).balance / unresolved_18160ddd) == 0x66);
        require(0x64);
        unresolved_9dfde201 = (0x66 * (address(this).balance / unresolved_18160ddd)) / 0x64;
        unresolved_18160ddd = 0;
        store_d = 0;
        require(0x0708);
        require(!(block.timestamp / 0x0708) > unresolved_085a596d);
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance - (unresolved_9dfde201 * arg1));
    }
    
    /// @custom:selector    0xc384ce82
    /// @custom:signature   Unresolved_c384ce82(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c384ce82(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xb1b2dfee
    /// @custom:signature   Unresolved_b1b2dfee(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b1b2dfee(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!msg.data.length < 0x64);
        address var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        require(address(this) == (address(arg1)));
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        require(arg2);
        require(arg2);
        require(((unresolved_9dfde201 * arg2) / arg2) == unresolved_9dfde201);
        require(!(unresolved_9dfde201 * arg2) > address(this).balance);
        require(!unresolved_18160ddd > arg2);
        require(unresolved_18160ddd);
        require(!unresolved_18160ddd == arg2);
        (bool success, bytes memory ret0) = address(arg0).transfer(unresolved_9dfde201 * arg2);
        return 0x01;
        require(unresolved_18160ddd);
        unresolved_9dfde201 = address(this).balance / unresolved_18160ddd;
        require(address(this).balance / unresolved_18160ddd);
        require(address(this).balance / unresolved_18160ddd);
        require((0x66 * (address(this).balance / unresolved_18160ddd)) / (address(this).balance / unresolved_18160ddd) == 0x66);
        require(0x64);
        unresolved_9dfde201 = (0x66 * (address(this).balance / unresolved_18160ddd)) / 0x64;
        unresolved_18160ddd = 0;
        store_d = 0;
        require(0x0708);
        require(!(block.timestamp / 0x0708) > unresolved_085a596d);
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance - (unresolved_9dfde201 * arg2));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xbd9b6d86
    /// @custom:signature   Unresolved_bd9b6d86() public
    function Unresolved_bd9b6d86() public {
        require(msg.sender == (address(store_h)));
        unresolved_8da5cb5b = (address(store_h)) | (uint96(unresolved_8da5cb5b));
        store_h = uint96(store_h);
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
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(address(arg0));
        store_h = (address(arg0)) | (uint96(store_h));
    }
}