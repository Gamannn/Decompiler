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
    uint256 public unresolved_a035b1fe;
    uint256 public unresolved_3dbcc8d1;
    string public unresolved_c57b13b2;
    bytes32 store_h;
    address store_g;
    bytes32 store_f;
    uint256 public unresolved_ea47cb24;
    
    event Event_62c4d87f();
    
    /// @custom:selector    0xae36853d
    /// @custom:signature   Unresolved_ae36853d(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ae36853d(uint256 arg0) public view returns (bytes memory) {
        uint256 var_a = arg0;
        uint256 var_c = var_c + (0x20 + (((0x1f + (((0x0100 * (!bytes1(storage_map_a[var_a]))) - 0x01) & (storage_map_a[var_a]) / 0x02)) / 0x20) * 0x20));
        if (!(((0x0100 * (!storage_map_a[var_a])) - 0x01) & (storage_map_a[var_a])) / 0x02) {
            if (0x1f < (((0x0100 * (!storage_map_a[var_a])) - 0x01) & (storage_map_a[var_a]) / 0x02)) {
                var_a = keccak256(var_a);
                if ((0x20 + var_c) + (((0x0100 * (!storage_map_a[var_a])) - 0x01) & (storage_map_a[var_a]) / 0x02) > (0x20 + (0x20 + var_c))) {
                    if (!var_c.length) {
                        return abi.encodePacked((0x20 + var_c) - var_c, var_c.length, (~((0x0100 ** (0x20 - (bytes1(var_c.length)))) - 0x01)) & (var_h));
                        return abi.encodePacked((0x20 + var_c) - var_c, var_c.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x57c468e4
    /// @custom:signature   Unresolved_57c468e4(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_57c468e4(uint256 arg0) public payable {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(!msg.value < unresolved_a035b1fe);
        require(!unresolved_a035b1fe > 0x2386f26fc10000);
        require(!store_f > unresolved_a035b1fe);
        require((unresolved_a035b1fe - store_f) == 0);
        require(unresolved_a035b1fe - store_f);
        require(((unresolved_a035b1fe - store_f) * 0x32) / (unresolved_a035b1fe - store_f) == 0x32);
        require(0x64);
        require(!(unresolved_ea47cb24 + (((unresolved_a035b1fe - store_f) * 0x32) / 0x64)) < unresolved_ea47cb24);
        unresolved_ea47cb24 = unresolved_ea47cb24 + (((unresolved_a035b1fe - store_f) * 0x32) / 0x64);
        require(!unresolved_a035b1fe > 0x2386f26fc10000);
        (bool success, bytes memory ret0) = address(store_g / 0x01).transfer((((unresolved_a035b1fe - store_f) * 0x32) / 0x64) + store_f);
        store_f = unresolved_a035b1fe;
        if (0x7d == 0) {
            if (0x7d) {
                if (((0x7d * unresolved_a035b1fe) / 0x7d) == unresolved_a035b1fe) {
                    if (0x64) {
                        unresolved_a035b1fe = (0x7d * unresolved_a035b1fe) / 0x64;
                        store_g = (address(msg.sender) * 0x01) | (uint96(store_g));
                        var_d = 0x07;
                        if (0x1f < var_a.length) {
                            unresolved_c57b13b2 = 0x01 + (var_a.length + var_a.length);
                            if (!var_a.length) {
                                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_c57b13b2)) - 0x01) & (unresolved_c57b13b2) / 0x02)) / 0x20)) > keccak256(var_d)) {
                                    }
                                    if (!store_f > unresolved_a035b1fe) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4311de8f
    /// @custom:signature   Unresolved_4311de8f() public
    function Unresolved_4311de8f() public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        unresolved_ea47cb24 = 0;
        (bool success, bytes memory ret0) = address(store_h / 0x01).transfer(unresolved_ea47cb24);
        emit Event_62c4d87f(unresolved_ea47cb24);
    }
}