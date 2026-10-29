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
    mapping(bytes32 => bytes32) storage_map_d;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_977ab3c2;
    
    event Event_7084f547();
    
    /// @custom:selector    0x248e1993
    /// @custom:signature   Unresolved_248e1993(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_248e1993(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_977ab3c2 = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0x54876921
    /// @custom:signature   Unresolved_54876921(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_54876921(uint256 arg0) public returns (bool) {
        require(!arg0 > 0);
        var_a = address(msg.sender);
        require(storage_map_c[var_a] < storage_map_c[var_a]);
        require(!storage_map_c[var_a] < storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        require(0x64);
        var_a = address(unresolved_8da5cb5b / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + ((arg0 * 0x02) / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 - ((arg0 * 0x02) / 0x64));
        emit Event_7084f547(address(msg.sender), arg0);
        return 0x01;
        require(!arg0 > 0);
        require(arg0 > 0);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0xb480eac0
    /// @custom:signature   Unresolved_b480eac0(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b480eac0(uint256 arg0) public returns (bool) {
        require(arg0 < unresolved_977ab3c2);
        require(!arg0 < unresolved_977ab3c2);
        address var_a = address(msg.sender);
        storage_map_c[var_a] = arg0;
        return 0x01;
        var_a = address(msg.sender);
        require(storage_map_c[var_a] > 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0x562c4784
    /// @custom:signature   Unresolved_562c4784(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_562c4784(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
}