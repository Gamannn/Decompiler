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
    address public unresolved_91f90157;
    address public unresolved_38af3eed;
    uint256 public unresolved_4f245ef7;
    uint256 public unresolved_d074a38d;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_d57bde79;
    
    event Event_daec4582();
    event Event_f4757a49();
    
    /// @custom:selector    0x1998aeef
    /// @custom:signature   Unresolved_1998aeef() public payable
    function Unresolved_1998aeef() public payable {
        require(!block.timestamp > (unresolved_4f245ef7 + unresolved_d074a38d));
        require(msg.value > unresolved_d57bde79);
        require(address(unresolved_91f90157 / 0x01) == 0);
        address var_a = address(unresolved_91f90157 / 0x01);
        storage_map_f[var_a] = storage_map_f[var_a] + unresolved_d57bde79;
        unresolved_91f90157 = (address(msg.sender) * 0x01) | (uint96(unresolved_91f90157));
        unresolved_d57bde79 = msg.value;
        emit Event_f4757a49(address(msg.sender), msg.value);
        unresolved_91f90157 = (address(msg.sender) * 0x01) | (uint96(unresolved_91f90157));
        unresolved_d57bde79 = msg.value;
        emit Event_f4757a49(address(msg.sender), msg.value);
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public returns (bool)
    function Unresolved_3ccfd60b() public returns (bool) {
        address var_a = address(msg.sender);
        if (!storage_map_f[var_a] > 0) {
            var_a = address(msg.sender);
            storage_map_f[var_a] = 0;
            (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_f[var_a]);
            var_a = address(msg.sender);
            storage_map_f[var_a] = storage_map_f[var_a];
            return 0;
            return 0x01;
            return 0x01;
        }
    }
    
    /// @custom:selector    0x2a24f46c
    /// @custom:signature   Unresolved_2a24f46c() public
    function Unresolved_2a24f46c() public {
        require(!block.timestamp < (unresolved_4f245ef7 + unresolved_d074a38d));
        require(!bytes1(store_g / 0x01));
        store_g = (0x01 * 0x01) | (uint248(store_g));
        emit Event_daec4582(address(unresolved_91f90157 / 0x01), unresolved_d57bde79);
        (bool success, bytes memory ret0) = address(unresolved_38af3eed / 0x01).transfer(unresolved_d57bde79);
    }
}