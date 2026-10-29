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
    mapping(bytes32 => bytes32) storage_map_d;
    address public unresolved_3a5381b5;
    uint256 public unresolved_27acbc20;
    mapping(bytes32 => bytes32) storage_map_e;
    
    event Event_884edad9();
    
    /// @custom:selector    0x020fe6e5
    /// @custom:signature   Unresolved_020fe6e5(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_020fe6e5(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x365b98b2
    /// @custom:signature   Unresolved_365b98b2(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_365b98b2(uint256 arg0) public view returns (address) {
        uint256 var_b = arg0;
        return address(storage_map_a[var_b] / 0x01);
    }
    
    /// @custom:selector    0x744fb6ca
    /// @custom:signature   Unresolved_744fb6ca(uint256 arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_744fb6ca(uint256 arg0, uint256 arg1, uint256 arg2) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(var_a.length == 0x41);
        require(!(bytes1(var_i)) < 0x1b);
        address var_p = ecrecover(uint256(keccak256(var_h)), bytes1(var_i), uint256(var_m), uint256(var_o));
        require(var_p);
        require(address(unresolved_3a5381b5 / 0x01) == (address(var_p)));
        uint256 var_q = arg0;
        require(address(storage_map_d[var_q] / 0x01) == (address(msg.sender)));
        var_q = arg0;
        require(storage_map_d[var_q] < arg1);
        var_q = arg0;
        storage_map_d[var_q] = arg1;
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg1 - storage_map_d[var_q]) * unresolved_27acbc20);
        emit Event_884edad9(address(msg.sender), (arg1 - storage_map_d[var_q]) * unresolved_27acbc20);
    }
    
    /// @custom:selector    0xdbbdf083
    /// @custom:signature   Unresolved_dbbdf083(uint256 arg0, address arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dbbdf083(uint256 arg0, address arg1) public {
        require(address(msg.sender) == (address(unresolved_3a5381b5 / 0x01)));
        uint256 var_a = arg0;
        storage_map_e[var_a] = (address(arg1) * 0x01) | (uint96(storage_map_e[var_a]));
    }
}