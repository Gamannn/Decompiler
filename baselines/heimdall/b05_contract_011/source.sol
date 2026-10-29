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
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_9e1a4d19;
    uint256 public unresolved_7b3e5e7b;
    address public unresolved_38af3eed;
    uint256 public unresolved_29dcb0cf;
    address public unresolved_6e66f6e9;
    
    event Event_e842aea7();
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   Unresolved_fd6b7ef8() public
    function Unresolved_fd6b7ef8() public {
        require(block.timestamp < unresolved_29dcb0cf);
        (bool success, bytes memory ret0) = address(unresolved_38af3eed / 0x01).transfer(unresolved_7b3e5e7b);
        emit Event_e842aea7(address(unresolved_38af3eed / 0x01), unresolved_7b3e5e7b, 0);
        uint256 var_b = 0;
        address var_d = address(this);
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_70a08231(var_d, var_e); // call
        var_d = address(unresolved_38af3eed / 0x01);
        uint256 var_e = var_f.length;
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_a9059cbb(var_d, var_e, var_g); // call
        unresolved_9e1a4d19 = 0;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
}