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
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_g;
    uint256 public fee;
    string public name;
    bytes32 store_e;
    uint256 public reducer;
    uint256 public totalSupply;
    bool public decimals;
    uint256 public minted;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public minReward;
    address public owner;
    
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_c[var_a] + arg1) > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = arg1 + storage_map_c[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1);
        var_a = address(msg.sender);
        require(storage_map_c[var_a] + storage_map_c[var_a] == (storage_map_c[var_a] + storage_map_c[var_a]));
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   withdrawEther() public
    function withdrawEther() public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(store_e);
        store_e = 0;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!storage_map_c[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_c[var_a] + arg2) > storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(arg1);
        storage_map_c[var_a] = arg2 + storage_map_c[var_a];
        emit Transfer(address(arg0), address(arg1), arg2);
        var_a = address(arg0);
        require(storage_map_c[var_a] + storage_map_c[var_a] == (storage_map_c[var_a] + storage_map_c[var_a]));
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x753ded15
    /// @custom:signature   failsOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function failsOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xcd9354e4
    /// @custom:signature   successesOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function successesOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_c[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        owner = (address(arg0)) | (uint96(owner));
    }
}