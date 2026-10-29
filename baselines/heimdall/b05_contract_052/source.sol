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
    mapping(bytes32 => bytes32) storage_map_b;
    mapping(bytes32 => bytes32) storage_map_a;
    
    event Event_2ddf2598();
    
    /// @custom:selector    0xb6b55f25
    /// @custom:signature   Unresolved_b6b55f25(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b6b55f25(uint256 arg0) public payable {
        uint256 var_a = arg0;
        storage_map_a[var_a] = msg.value + storage_map_a[var_a];
    }
    
    /// @custom:selector    0xd5a24249
    /// @custom:signature   Unresolved_d5a24249(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d5a24249(uint256 arg0, uint256 arg1) public {
        require(arg0 > 0x01, "SafeMath: multiplication overflow");
        require(arg1 > 0x01, "SafeMath: multiplication overflow");
        require(arg0, "SafeMath: multiplication overflow");
        require(arg0, "SafeMath: multiplication overflow");
        require(((arg1 * arg0) / arg0) == arg1, "SafeMath: multiplication overflow");
        uint256 var_f = arg1 * arg0;
        storage_map_b[var_f] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_f]);
        emit Event_2ddf2598(arg1 * arg0);
        var_f = 0;
        storage_map_b[var_f] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_f]);
        emit Event_2ddf2598(0);
    }
    
    /// @custom:selector    0x2526dd15
    /// @custom:signature   Unresolved_2526dd15(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2526dd15(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        return storage_map_a[var_a];
    }
}