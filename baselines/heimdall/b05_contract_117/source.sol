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
    uint256 public unresolved_45f988a4;
    mapping(bytes32 => bytes32) storage_map_m;
    uint256 public unresolved_29dcb0cf;
    bytes32 store_h;
    address public unresolved_6e66f6e9;
    address public unresolved_38af3eed;
    uint256 public unresolved_fbd7c5f1;
    uint256 public unresolved_7a3a0e84;
    uint256 public unresolved_7b3e5e7b;
    uint256 public unresolved_a9ea1896;
    uint256 public unresolved_aba61514;
    mapping(bytes32 => bytes32) storage_map_k;
    uint256 public unresolved_0b97bc86;
    
    event Event_ec3f991c();
    event Event_e842aea7();
    
    /// @custom:selector    0x01cb3b20
    /// @custom:signature   Unresolved_01cb3b20() public
    function Unresolved_01cb3b20() public {
        if (block.timestamp < unresolved_29dcb0cf) {
            if (unresolved_7b3e5e7b < unresolved_7a3a0e84) {
                store_h = (0x01 * 0x0100) | (uint248(store_h));
                store_h = (0x01 * 0x01) | (uint248(store_h));
                emit Event_ec3f991c(address(unresolved_38af3eed / 0x01), unresolved_7b3e5e7b);
                store_h = (0x01 * 0x0100) | (uint248(store_h));
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   Unresolved_fd6b7ef8() public
    function Unresolved_fd6b7ef8() public {
        if (block.timestamp < unresolved_29dcb0cf) {
            if (store_h / 0x01) {
                if (!store_h / 0x01) {
                    if (!(address(unresolved_38af3eed / 0x01)) == (address(msg.sender))) {
                        (bool success, bytes memory ret0) = address(unresolved_38af3eed / 0x01).transfer(unresolved_7b3e5e7b);
                        store_h = (0 * 0x01) | (uint248(store_h));
                        emit Event_e842aea7(address(unresolved_38af3eed / 0x01), unresolved_7b3e5e7b, 0);
                        if (!store_h / 0x01) {
                            var_d = address(msg.sender);
                            storage_map_m[var_d] = 0;
                            if (!storage_map_m[var_d] > 0) {
                                (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_m[var_d]);
                                var_d = address(msg.sender);
                                storage_map_m[var_d] = storage_map_m[var_d];
                                if (!store_h / 0x01) {
                                    if (!(address(unresolved_38af3eed / 0x01)) == (address(msg.sender))) {
                                        (bool success, bytes memory ret0) = address(unresolved_38af3eed / 0x01).transfer(unresolved_7b3e5e7b);
                                        store_h = (0 * 0x01) | (uint248(store_h));
                                        emit Event_e842aea7(address(unresolved_38af3eed / 0x01), unresolved_7b3e5e7b, 0);
                                        if (!store_h / 0x01) {
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}