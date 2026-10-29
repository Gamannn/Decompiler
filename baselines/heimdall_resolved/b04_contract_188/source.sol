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
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public active;
    uint256 store_b;
    uint256 public price;
    
    
    /// @custom:selector    0x30e4f9aa
    /// @custom:signature   contractbalance() public returns (uint256)
    function contractbalance() public returns (uint256) {
        address var_b = address(this);
        require(address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).code.length);
        (bool success, bytes memory ret0) = address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xc497da8d
    /// @custom:signature   used(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function used(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x01fe45e1
    /// @custom:signature   settings(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function settings(uint256 arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        require(!(address(msg.sender)) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        require(!arg0 > 0);
        store_b = arg0;
        active = arg1;
        return 0x01;
        active = arg1;
        return 0x01;
        return 0;
    }
    
    /// @custom:selector    0x04c76af0
    /// @custom:signature   withdrawAdmin() public returns (bool)
    function withdrawAdmin() public returns (bool) {
        require(address(msg.sender) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        address var_b = address(this);
        require(address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).code.length);
        (bool success, bytes memory ret0) = address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length == 0);
        require(!(address(msg.sender)) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        var_b = address(msg.sender);
        require(address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).code.length);
        (bool success, bytes memory ret0) = address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(!(address(this).balance) > 0);
        return 0x01;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        return 0x01;
    }
    
    /// @custom:selector    0x26a49e37
    /// @custom:signature   price(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function price(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        require(!(address(msg.sender)) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        price = arg0;
        return 0x01;
        return 0;
    }
}