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
    bytes32 store_a;
    bytes32 store_c;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public allDeposits;
    uint256 public lastPayment;
    uint256 public allPercents;
    uint256 public allBeneficiaries;
    mapping(bytes32 => bytes32) storage_map_d;
    
    
    /// @custom:selector    0x3a2d8784
    /// @custom:signature   getDepositMultiplier() public view
    function getDepositMultiplier() public view {
        if (!store_a) {
            if (store_a) {
                if (((0x0de0b6b3a7640000 * store_a) / store_a) == 0x0de0b6b3a7640000) {
                    if (!store_a) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xb5d29f21
    /// @custom:signature   authorizationPayment() public view returns (bool)
    function authorizationPayment() public view returns (bool) {
        address var_a = msg.sender;
        if (!0 < storage_map_b[var_a]) {
            var_a = msg.sender;
            if (!(store_c + storage_map_b[var_a]) < storage_map_b[var_a]) {
                if (block.timestamp < (store_c + storage_map_b[var_a])) {
                    return 0;
                    return 0x01;
                    if (!0 < storage_map_b[var_a]) {
                        return 0x01;
                        return 0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x2a6dd8c9
    /// @custom:signature   getPercent() public view
    function getPercent() public view {
        if (!store_a) {
            if (store_a) {
                if (((0x0de0b6b3a7640000 * store_a) / store_a) == 0x0de0b6b3a7640000) {
                    if (!store_a) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x7c67a3e2
    /// @custom:signature   time(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function time(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
}