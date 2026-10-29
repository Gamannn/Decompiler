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
    uint256 public unresolved_21858521;
    address store_f;
    bytes32 store_o;
    string public unresolved_200d2ed2;
    address store_j;
    uint256 store_k;
    mapping(bytes32 => bytes32) storage_map_n;
    address public unresolved_fe188184;
    address store_h;
    uint256 public unresolved_146ca531;
    address store_e;
    address store_i;
    uint256 public unresolved_3ccc8193;
    bytes32 store_g;
    bytes32 store_d;
    
    
    /// @custom:selector    0xc8199826
    /// @custom:signature   Unresolved_c8199826() public payable
    function Unresolved_c8199826() public payable {
        require(!(bytes1(store_d / 0x01)) == 0x01);
        store_d = (0x01 * 0x01) | (uint248(store_d));
        require(msg.value == 0x2386f26fc10000);
        require(!unresolved_21858521 == 0x05);
        unresolved_21858521 = unresolved_21858521 - 0x01;
        store_e = (address(msg.sender) * 0x01) | (uint96(store_e));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!unresolved_21858521 == 0x04);
        unresolved_21858521 = unresolved_21858521 - 0x01;
        store_f = (address(msg.sender) * 0x01) | (uint96(store_f));
        require(0x02);
        (bool success, bytes memory ret0) = address(store_g / 0x01).transfer(0x11c37937e08000);
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!unresolved_21858521 == 0x03);
        unresolved_21858521 = unresolved_21858521 - 0x01;
        store_h = (address(msg.sender) * 0x01) | (uint96(store_h));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!unresolved_21858521 == 0x02);
        unresolved_21858521 = unresolved_21858521 - 0x01;
        store_i = (address(msg.sender) * 0x01) | (uint96(store_i));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!unresolved_21858521 == 0x01);
        store_j = (address(msg.sender) * 0x01) | (uint96(store_j));
        unresolved_21858521 = 0x05;
        unresolved_146ca531 = unresolved_146ca531 + 0x01;
        require(0x07d0);
        store_k = ((blockhash(block.number - store_k) / 0x01) % 0x07d0) + 0x01;
        require(0x05);
        unresolved_3ccc8193 = ((blockhash(block.number - store_k) / 0x01) % 0x05) + 0x01;
        require(0x02);
        require(!(((blockhash(block.number - store_k) / 0x01) % 0x05) + 0x01) == 0x01);
        require(!(((blockhash(block.number - store_k) / 0x01) % 0x05) + 0x01) == 0x02);
        (bool success, bytes memory ret0) = address(store_f / 0x01).transfer(0x9fdf42f6e48000);
        unresolved_fe188184 = (address(store_f / 0x01) * 0x01) | (uint96(unresolved_fe188184));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!(((blockhash(block.number - store_k) / 0x01) % 0x05) + 0x01) == 0x03);
        (bool success, bytes memory ret0) = address(store_h / 0x01).transfer(0x9fdf42f6e48000);
        unresolved_fe188184 = (address(store_h / 0x01) * 0x01) | (uint96(unresolved_fe188184));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!(((blockhash(block.number - store_k) / 0x01) % 0x05) + 0x01) == 0x04);
        (bool success, bytes memory ret0) = address(store_i / 0x01).transfer(0x9fdf42f6e48000);
        unresolved_fe188184 = (address(store_i / 0x01) * 0x01) | (uint96(unresolved_fe188184));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!(((blockhash(block.number - store_k) / 0x01) % 0x05) + 0x01) == 0x05);
        (bool success, bytes memory ret0) = address(store_j / 0x01).transfer(0x9fdf42f6e48000);
        unresolved_fe188184 = (address(store_j / 0x01) * 0x01) | (uint96(unresolved_fe188184));
        store_d = (0 * 0x01) | (uint248(store_d));
        store_d = (0 * 0x01) | (uint248(store_d));
        (bool success, bytes memory ret0) = address(store_e / 0x01).transfer(0x9fdf42f6e48000);
        unresolved_fe188184 = (address(store_e / 0x01) * 0x01) | (uint96(unresolved_fe188184));
        store_d = (0 * 0x01) | (uint248(store_d));
        store_d = (0 * 0x01) | (uint248(store_d));
        store_d = (0 * 0x01) | (uint248(store_d));
        require(!(((0x0100 * (!bytes1(unresolved_200d2ed2))) - 0x01) & (unresolved_200d2ed2)) / 0x02);
        require(0x1f < (((0x0100 * (!bytes1(unresolved_200d2ed2))) - 0x01) & (unresolved_200d2ed2) / 0x02));
        var_b = 0x04;
        require((var_c + (((0x0100 * (!bytes1(unresolved_200d2ed2))) - 0x01) & (unresolved_200d2ed2) / 0x02)) > (0x20 + var_c));
        require(!(uint256(keccak256(var_d))) == (uint256(keccak256(var_d))));
        selfdestruct(address(store_o / 0x01));
    }
    
    /// @custom:selector    0x86a5ff97
    /// @custom:signature   Unresolved_86a5ff97(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_86a5ff97(uint256 arg0) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(!(address(msg.sender)) == (address(store_o / 0x01)));
        var_d = 0x04;
        if (0x1f < var_a.length) {
            unresolved_200d2ed2 = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_200d2ed2)) - 0x01) & (unresolved_200d2ed2) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6bf8b92d
    /// @custom:signature   Unresolved_6bf8b92d(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_6bf8b92d(uint32 arg0) public {
        require(!(address(msg.sender)) == (address(store_o / 0x01)));
        store_k = uint32(arg0);
        if (0x07d0) {
            store_k = ((blockhash(block.number - store_k) / 0x01) % 0x07d0) + 0x01;
        }
    }
}