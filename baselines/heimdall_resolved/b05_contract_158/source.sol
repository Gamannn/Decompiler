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
    mapping(bytes32 => bytes32) storage_map_e;
    address public ownerAddress;
    uint256 public countOfInvestors;
    uint256 public stepTime;
    
    
    /// @custom:selector    0x7960eff8
    /// @custom:signature   percentWithdraw(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function percentWithdraw(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xe3d670d7
    /// @custom:signature   balance(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balance(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x8090114f
    /// @custom:signature   percentRate() public view returns (uint256)
    function percentRate() public view returns (uint256) {
        if (!(address(this).balance) < 0x3635c9adc5dea00000) {
            if (address(this).balance < 0x3635c9adc5dea00000) {
                if (!(address(this).balance) < 0x878678326eac900000) {
                    if (address(this).balance < 0x878678326eac900000) {
                        if (!(address(this).balance) < 0x010f0cf064dd59200000) {
                            if (address(this).balance < 0x010f0cf064dd59200000) {
                                return 0x5a;
                                return 0;
                                return 0x54;
                                if (address(this).balance < 0x878678326eac900000) {
                                    return 0x54;
                                    return 0x48;
                                    if (address(this).balance < 0x3635c9adc5dea00000) {
                                        return 0x48;
                                        return 0x3c;
                                    }
                                }
                            }
                        }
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
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x6b46c8c3
    /// @custom:signature   payoutAmount() public view
    function payoutAmount() public view {
        if (!(address(this).balance) < 0x3635c9adc5dea00000) {
            if (address(this).balance < 0x3635c9adc5dea00000) {
                if (!(address(this).balance) < 0x878678326eac900000) {
                    if (address(this).balance < 0x878678326eac900000) {
                        if (!(address(this).balance) < 0x010f0cf064dd59200000) {
                            if (address(this).balance < 0x010f0cf064dd59200000) {
                                address var_a = address(msg.sender);
                                if (!storage_map_e[var_a] > block.timestamp) {
                                    if (stepTime) {
                                        var_a = address(msg.sender);
                                        if (!storage_map_e[var_a] == 0) {
                                            if (storage_map_e[var_a]) {
                                                if ((storage_map_e[var_a] * 0x5a) / storage_map_e[var_a] == 0x5a) {
                                                    if (0x03e8) {
                                                        var_a = address(msg.sender);
                                                        if (!((storage_map_e[var_a] * 0x5a) / 0x03e8) == 0) {
                                                            if ((storage_map_e[var_a] * 0x5a) / 0x03e8) {
                                                                if (((storage_map_e[var_a] * 0x5a) / 0x03e8) * ((block.timestamp - storage_map_e[var_a]) / stepTime) / ((storage_map_e[var_a] * 0x5a) / 0x03e8) == ((block.timestamp - storage_map_e[var_a]) / stepTime)) {
                                                                    if (0x18) {
                                                                        var_a = address(msg.sender);
                                                                        if (!storage_map_e[var_a] > block.timestamp) {
                                                                            if (address(this).balance < 0x878678326eac900000) {
                                                                            }
                                                                        }
                                                                        if (address(this).balance < 0x3635c9adc5dea00000) {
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
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4883c329
    /// @custom:signature   allPercentWithdraw(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function allPercentWithdraw(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
}