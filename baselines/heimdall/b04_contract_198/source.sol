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
    address store_b;
    mapping(bytes32 => bytes32) storage_map_a;
    
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public view
    function Unresolved_3ccfd60b() public view {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        require(storage_map_a[var_a]);
        require((storage_map_a[var_a] * 0x03) / storage_map_a[var_a] == 0x03);
        require(0x64 > 0);
        require(0x64);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        require(!0x015180 == 0);
        require(0x015180);
    }
    
    /// @custom:selector    0x5a9b0b89
    /// @custom:signature   Unresolved_5a9b0b89() public view
    function Unresolved_5a9b0b89() public view {
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        require(storage_map_a[var_a]);
        require((storage_map_a[var_a] * 0x03) / storage_map_a[var_a] == 0x03);
        require(0x64 > 0);
        require(0x64);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        require(!0x015180 == 0);
        require(0x015180);
    }
    
    /// @custom:selector    0xe8b5e51f
    /// @custom:signature   Unresolved_e8b5e51f() public payable
    function Unresolved_e8b5e51f() public payable {
        require(msg.value > 0x2386f26fc10000);
        require(0x05 > 0);
        require(0x05);
        (bool success, bytes memory ret0) = address(store_b / 0x01).transfer(msg.value / 0x05);
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        require(storage_map_a[var_a]);
        require((storage_map_a[var_a] * 0x03) / storage_map_a[var_a] == 0x03);
        require(0x64 > 0);
        require(0x64);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        require(!0x015180 == 0);
        require(0x015180);
        var_a = address(msg.sender);
        storage_map_a[var_a] = block.timestamp;
        var_a = address(msg.sender);
        storage_map_a[var_a] = msg.value;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        require(!(address(arg0)) == 0);
        store_b = (address(arg0) * 0x01) | (uint96(store_b));
    }
}