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
    string public constant unresolved_06fdde03 = "Smart Advertising Transaction Token";
    uint256 public constant unresolved_18160ddd = 20000000000000000000000000000;
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "SATT";
    
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_d;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_b;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_a[var_a]);
        var_a = address(arg0);
        require((storage_map_a[var_a] + arg1) > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        require(address(arg0).codehash == 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470);
        require(address(arg0).codehash == 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470);
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        address var_d = msg.sender;
        uint256 var_f = 0;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_f ether }Unresolved_8397cc94(var_d); // call
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(!address(arg0).codehash);
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xbe45fd62
    /// @custom:signature   Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        require(!arg2 > 0x0100000000);
        require(!bytes1((var_e >> 0xf8) << 0xf8));
        require(address(arg0));
        address var_f = address(msg.sender);
        require(!arg1 > storage_map_b[var_f]);
        var_f = address(arg0);
        require((storage_map_b[var_f] + arg1) > storage_map_b[var_f]);
        var_f = address(msg.sender);
        storage_map_b[var_f] = storage_map_b[var_f] - arg1;
        var_f = address(arg0);
        storage_map_b[var_f] = arg1 + storage_map_b[var_f];
        require(address(arg0).codehash == 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470);
        require(address(arg0).codehash == 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470);
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        address var_h = msg.sender;
        uint256 var_j = 0;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_j ether }Unresolved_8397cc94(var_h); // call
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(!address(arg0).codehash);
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg1);
        require((storage_map_a[var_a] + arg2) > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
        require(address(arg1).codehash == 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470);
        require(address(arg1).codehash == 0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470);
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
        address var_d = msg.sender;
        uint256 var_f = 0;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: var_f ether }Unresolved_8397cc94(var_d); // call
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
        require(!address(arg1).codehash);
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0xc0ee0b8a
    /// @custom:signature   Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public pure
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public pure {
        require(!arg2 > 0x0100000000);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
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
    
    /// @custom:selector    0xf5537ede
    /// @custom:signature   Unresolved_f5537ede(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_f5537ede(address arg0, address arg1, uint256 arg2) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
}