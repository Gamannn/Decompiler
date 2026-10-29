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
    mapping(bytes32 => bytes32) storage_map_c;
    bytes32 store_a;
    mapping(bytes32 => bytes32) storage_map_b;
    
    event Event_0dc8f435();
    
    /// @custom:selector    0x354284f2
    /// @custom:signature   Unresolved_354284f2() public
    function Unresolved_354284f2() public {
        require(!block.timestamp > store_a);
        require(block.timestamp > store_a);
        require(0x64);
        var_a = address(msg.sender);
        storage_map_b[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_a] / 0x64);
        emit Event_0dc8f435(address(msg.sender), storage_map_b[var_a] / 0x64);
        store_a = store_a + 0x78;
        var_a = address(msg.sender);
        require(storage_map_b[var_a] > 0);
    }
    
    /// @custom:selector    0x4a3f17e7
    /// @custom:signature   Unresolved_4a3f17e7(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4a3f17e7(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xe58fc54c
    /// @custom:signature   Unresolved_e58fc54c(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e58fc54c(address arg0) public returns (bool) {
        require(address(msg.sender) == 0x239c09c910ea910994b320ebdc6bb159e71d0b30);
        require(block.timestamp > store_a);
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(0x64);
        var_b = 0x239c09c910ea910994b320ebdc6bb159e71d0b30;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        return var_d.length;
    }
}