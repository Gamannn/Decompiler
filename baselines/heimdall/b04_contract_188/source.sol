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
    uint256 public unresolved_02fb0c5e;
    uint256 store_b;
    uint256 public unresolved_a035b1fe;
    
    
    /// @custom:selector    0x30e4f9aa
    /// @custom:signature   Unresolved_30e4f9aa() public returns (uint256)
    function Unresolved_30e4f9aa() public returns (uint256) {
        address var_b = address(this);
        require(address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).code.length);
        (bool success, bytes memory ret0) = address(0xfe417d8eef16948ba0301c05f5cba87e2c1c51c8).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xc497da8d
    /// @custom:signature   Unresolved_c497da8d(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c497da8d(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x01fe45e1
    /// @custom:signature   Unresolved_01fe45e1(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_01fe45e1(uint256 arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        require(!(address(msg.sender)) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        require(!arg0 > 0);
        store_b = arg0;
        unresolved_02fb0c5e = arg1;
        return 0x01;
        unresolved_02fb0c5e = arg1;
        return 0x01;
        return 0;
    }
    
    /// @custom:selector    0x04c76af0
    /// @custom:signature   Unresolved_04c76af0() public returns (bool)
    function Unresolved_04c76af0() public returns (bool) {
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
    /// @custom:signature   Unresolved_26a49e37(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_26a49e37(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        require(!(address(msg.sender)) == 0x67dc443aecece8353fe158e5f562873808f12c11);
        unresolved_a035b1fe = arg0;
        return 0x01;
        return 0;
    }
}