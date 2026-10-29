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
    address public unresolved_fe188184;
    address public unresolved_8da5cb5b;
    address public unresolved_f6b4dfb4;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_d504cb65;
    
    event Event_8be0079c();
    
    /// @custom:selector    0x55ec671a
    /// @custom:signature   Unresolved_55ec671a() public view returns (bytes memory)
    function Unresolved_55ec671a() public view returns (bytes memory) {
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] < storage_map_c[var_a]) {
            return abi.encodePacked(0x01, storage_map_c[var_a], address(unresolved_fe188184));
            return abi.encodePacked(0, storage_map_c[var_a], address(unresolved_fe188184));
        }
    }
    
    /// @custom:selector    0x10fe7c48
    /// @custom:signature   Unresolved_10fe7c48(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_10fe7c48(uint256 arg0) public payable {
        var_a = address(msg.sender);
        require(storage_map_c[var_a] < storage_map_c[var_a]);
        var_a = address(unresolved_f6b4dfb4);
        require(storage_map_c[var_a] < 0x64);
        require(msg.value == unresolved_d504cb65);
        require(!arg0 > 0);
        require(arg0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        var_a = address(unresolved_f6b4dfb4);
        var_b = 0x01;
        storage_map_c[var_a] = var_b + storage_map_c[var_a];
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a];
        require(block.timestamp);
        var_a = address(unresolved_f6b4dfb4);
        storage_map_c[var_a] = (keccak256(var_d) / block.timestamp) + storage_map_c[var_a];
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a];
        var_a = storage_map_c[var_a];
        storage_map_c[var_a] = (address(msg.sender)) | (uint96(storage_map_c[var_a]));
        var_a = address(unresolved_f6b4dfb4);
        require(!storage_map_c[var_a] == storage_map_c[var_a]);
        var_a = address(unresolved_f6b4dfb4);
        storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
        var_a = address(unresolved_f6b4dfb4);
        require(0x64);
        var_a = (keccak256(var_d) % 0x64) + 0x01;
        (bool success, bytes memory ret0) = address(storage_map_c[var_a]).transfer(0x63 * unresolved_d504cb65);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(unresolved_d504cb65);
        unresolved_fe188184 = (address(storage_map_c[var_a])) | (uint96(unresolved_fe188184));
        var_a = address(unresolved_f6b4dfb4);
        storage_map_c[var_a] = 0;
        var_a = address(unresolved_f6b4dfb4);
        storage_map_c[var_a] = 0;
    }
    
    /// @custom:selector    0x0ca1a6a0
    /// @custom:signature   Unresolved_0ca1a6a0(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0ca1a6a0(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0x6246d7fb
    /// @custom:signature   Unresolved_6246d7fb(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_6246d7fb(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xedd7bb75
    /// @custom:signature   Unresolved_edd7bb75(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_edd7bb75(uint256 arg0) public {
        address var_a = address(unresolved_f6b4dfb4);
        require(!storage_map_c[var_a]);
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_d504cb65 = arg0;
    }
    
    /// @custom:selector    0x65704506
    /// @custom:signature   Unresolved_65704506(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_65704506(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
}