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
    mapping(bytes32 => bytes32) storage_map_g;
    bool public unresolved_09d8da2e;
    bytes32 store_e;
    address public unresolved_9ca15d59;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    mapping(bytes32 => bytes32) storage_map_f;
    
    event Event_bd3410e9();
    event Event_9ef5e075();
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(!((!(((address(msg.sender)) == (address((((unresolved_09d8da2e / 0x01))))))))), "only owner can call this function");
        if (address(arg0) == 0) {
            unresolved_09d8da2e = (address(arg0) * 0x01) | (uint96(unresolved_09d8da2e));
        }
    }
    
    /// @custom:selector    0xba9d407a
    /// @custom:signature   Unresolved_ba9d407a(uint256 arg0) public returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ba9d407a(uint256 arg0) public returns (address) {
        uint256 var_b = uint256(arg0);
        require(address(unresolved_9ca15d59 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9ca15d59 / 0x01).{ value: 0 ether }Unresolved_ba9d407a(var_b); // call
        require(!ret0.length < 0x20);
        require(address(var_c.length) == 0);
        return address(var_c.length);
        uint256 var_d = uint256(arg0);
        return address(storage_map_c[var_d] / 0x01);
    }
    
    /// @custom:selector    0xd9af3da0
    /// @custom:signature   Unresolved_d9af3da0(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d9af3da0(uint256 arg0) public view returns (address) {
        uint256 var_b = uint256(arg0);
        return address(storage_map_d[var_b] / 0x01);
    }
    
    /// @custom:selector    0x68b9a64a
    /// @custom:signature   Unresolved_68b9a64a(address arg0) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_68b9a64a(address arg0) public returns (uint256) {
        address var_b = address(arg0);
        require(address(unresolved_9ca15d59 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9ca15d59 / 0x01).{ value: 0 ether }Unresolved_f6b06d75(var_b); // call
        require(!ret0.length < 0x20);
        require(uint256(var_c.length) == 0);
        address var_d = address(arg0);
        return uint256(storage_map_c[var_d]);
        return uint256(var_c.length);
    }
    
    /// @custom:selector    0x93e7d6c6
    /// @custom:signature   Unresolved_93e7d6c6(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_93e7d6c6(uint256 arg0) public payable {
        require(!(!(bytes1(unresolved_09d8da2e / 0x010000000000000000000000000000000000000000)) == 0), "contract current is lock status");
        require(!(address(msg.sender).code.length > 0), "msg.sender must equipt tx.origin");
        require(!(!(address(msg.sender)) == (address(tx.origin))), "msg.sender must equipt tx.origin");
        require(msg.value == store_e);
        uint256 var_f = uint256(arg0);
        require(!(!(address(storage_map_f[var_f] / 0x01)) == 0), "current name has been used or current address has been one name");
        require(!(!0x01 == 0), "current name has been used or current address has been one name");
        var_f = uint256(arg0);
        storage_map_f[var_f] = (address(msg.sender) * 0x01) | (uint96(storage_map_f[var_f]));
        var_f = address(msg.sender);
        storage_map_f[var_f] = uint256(arg0);
        emit Event_bd3410e9(address(msg.sender), uint256(arg0));
        var_f = address(msg.sender);
        require(uint256(storage_map_f[var_f]) == 0);
        var_b = address(msg.sender);
        uint256 var_d = uint256(arg0);
        require(address(unresolved_9ca15d59 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9ca15d59 / 0x01).{ value: 0 ether }Unresolved_c9af2418(var_b, var_d); // call
        require(!(ret0.length < 0x20), "current name has been used or current address has been one name");
        require(!(!(bytes1(var_c.length)) == 0), "current name has been used or current address has been one name");
        require(!(!(bytes1(var_c.length)) == 0), "current name has been used or current address has been one name");
        var_f = uint256(arg0);
        storage_map_f[var_f] = (address(msg.sender) * 0x01) | (uint96(storage_map_f[var_f]));
        var_f = address(msg.sender);
        storage_map_f[var_f] = uint256(arg0);
        emit Event_bd3410e9(address(msg.sender), uint256(arg0));
    }
    
    /// @custom:selector    0xf6b06d75
    /// @custom:signature   Unresolved_f6b06d75(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f6b06d75(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return uint256(storage_map_d[var_b]);
    }
    
    /// @custom:selector    0xa1f91057
    /// @custom:signature   Unresolved_a1f91057(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a1f91057(uint256 arg0) public {
        require(!((!(((address(msg.sender)) == (address((((unresolved_09d8da2e / 0x01))))))))), "only owner can call this function");
        require(!((bytes1(unresolved_09d8da2e / 0x010000000000000000000000000000000000000000)) == arg0), " updateLock new status == old status");
        unresolved_09d8da2e = (arg0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_09d8da2e));
    }
    
    /// @custom:selector    0xc9af2418
    /// @custom:signature   Unresolved_c9af2418(address arg0, uint256 arg1) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_c9af2418(address arg0, uint256 arg1) public returns (uint256) {
        uint256 var_a = uint256(arg1);
        require(address(storage_map_g[var_a] / 0x01) == 0);
        return 0x01;
        var_a = address(arg0);
        require(uint256(storage_map_g[var_a]) == 0);
        return 0x02;
        address var_d = address(arg0);
        require(address(unresolved_9ca15d59 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_9ca15d59 / 0x01).{ value: 0 ether }Unresolved_c9af2418(var_d); // call
        require(!ret0.length < 0x20);
        require(bytes1(var_f.length) == 0);
        return bytes1(var_f.length);
        return 0;
    }
    
    /// @custom:selector    0x2d90ae94
    /// @custom:signature   Unresolved_2d90ae94() public
    function Unresolved_2d90ae94() public {
        require(!((!(((address(msg.sender)) == (address((((unresolved_09d8da2e / 0x01))))))))), "only owner can call this function");
        require(!(address(msg.sender).code.length > 0), "msg.sender must equipt tx.origin");
        require(!(!(address(msg.sender)) == (address(tx.origin))), "msg.sender must equipt tx.origin");
        (bool success, bytes memory ret0) = address(unresolved_09d8da2e / 0x01).transfer(address(this).balance);
        emit Event_9ef5e075(address(this).balance);
    }
}