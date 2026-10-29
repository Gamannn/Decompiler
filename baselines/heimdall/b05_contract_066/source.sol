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
    uint256 public unresolved_5ed9ebfc;
    uint256 public unresolved_8ac27f5f;
    uint256 public unresolved_702cb4c3;
    uint256 public unresolved_cb76b172;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_bc40b52a;
    uint256 public unresolved_8620410b;
    address public unresolved_050895ff;
    address public unresolved_fc0c546a;
    uint256 public unresolved_da5f838d;
    mapping(bytes32 => bytes32) storage_map_j;
    address public unresolved_ababa4a7;
    uint256 public unresolved_77f3293a;
    
    event Event_8e5d322e();
    
    /// @custom:selector    0x31198d19
    /// @custom:signature   Unresolved_31198d19(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_31198d19(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0x63ae8d6c
    /// @custom:signature   Unresolved_63ae8d6c(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_63ae8d6c(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_050895ff / 0x01)));
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_702cb4c3 = arg0;
        if (unresolved_702cb4c3) {
            if (0x0a) {
                unresolved_8620410b = (0x0de0b6b3a7640000 / unresolved_702cb4c3) / 0x0a;
                emit Event_8e5d322e(block.timestamp, unresolved_702cb4c3);
            }
        }
    }
    
    /// @custom:selector    0xfb3ab12b
    /// @custom:signature   Unresolved_fb3ab12b(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_fb3ab12b(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_77f3293a = arg0;
    }
    
    /// @custom:selector    0xb701dc14
    /// @custom:signature   Unresolved_b701dc14(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b701dc14(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_050895ff = (address(arg0) * 0x01) | (uint96(unresolved_050895ff));
    }
    
    /// @custom:selector    0x9b19251a
    /// @custom:signature   Unresolved_9b19251a(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9b19251a(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_j[var_b] / 0x01));
    }
    
    /// @custom:selector    0xba8029bb
    /// @custom:signature   Unresolved_ba8029bb(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ba8029bb(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_bc40b52a = arg0;
    }
    
    /// @custom:selector    0x274448ff
    /// @custom:signature   Unresolved_274448ff(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_274448ff(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_j[var_b];
    }
}