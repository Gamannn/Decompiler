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
    uint256 public marketEggs;
    bytes32 store_e;
    bool public initialized;
    uint256 public ceoDevfund;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public STARTING_SHRIMP;
    mapping(bytes32 => bytes32) storage_map_c;
    bytes32 store_f;
    uint256 public EGGS_TO_HATCH_1SHRIMP;
    
    
    /// @custom:selector    0x3b653755
    /// @custom:signature   seedMarket(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function seedMarket(uint256 arg0) public payable {
        require(!marketEggs);
        initialized = 0x01 | (uint248(initialized));
        marketEggs = arg0;
    }
    
    /// @custom:selector    0x43ce7422
    /// @custom:signature   getMyEggs() public view returns (uint256)
    function getMyEggs() public view returns (uint256) {
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (block.timestamp - storage_map_c[var_a]) {
                    if (!(0 + storage_map_c[var_a]) < storage_map_c[var_a]) {
                        return 0 + storage_map_c[var_a];
                        if (block.timestamp - storage_map_c[var_a]) {
                            if (storage_map_c[var_a] * (block.timestamp - storage_map_c[var_a]) / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                                if (EGGS_TO_HATCH_1SHRIMP) {
                                    if (EGGS_TO_HATCH_1SHRIMP) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4f74acfe
    /// @custom:signature   buyEggs() public view
    function buyEggs() public view {
        require(bytes1(initialized));
        if (!msg.value > (address(this).balance)) {
            if (store_e) {
                if (store_e) {
                    if (((marketEggs * store_e) / store_e) == marketEggs) {
                        if (store_e) {
                            if (store_e) {
                                if ((((address(this).balance - msg.value) * store_e) / store_e) == (address(this).balance - msg.value)) {
                                    if (store_f) {
                                        if (store_f) {
                                            if (((msg.value * store_f) / store_f) == msg.value) {
                                                if (!((msg.value * store_f) + ((address(this).balance - msg.value) * store_e)) < ((address(this).balance - msg.value) * store_e)) {
                                                    if (msg.value) {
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
    
    /// @custom:selector    0x3bc0461a
    /// @custom:signature   devFee(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function devFee(uint256 arg0) public pure returns (uint256) {
        if (arg0) {
            if (arg0) {
                if (((0x04 * arg0) / arg0) == 0x04) {
                    if (0x64) {
                        return (0x04 * arg0) / 0x64;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x23b3c771
    /// @custom:signature   getFreeShrimp() public
    function getFreeShrimp() public {
        require(bytes1(initialized));
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = block.timestamp;
        storage_map_c[var_a] = STARTING_SHRIMP;
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   getBalance() public view returns (uint256)
    function getBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x26fd8422
    /// @custom:signature   calculateEggBuy(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function calculateEggBuy(uint256 arg0, uint256 arg1) public view {
        if (store_e) {
            if (store_e) {
                if (((marketEggs * store_e) / store_e) == marketEggs) {
                    if (store_e) {
                        if (store_e) {
                            if (((arg1 * store_e) / store_e) == arg1) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (arg1 * store_e)) < (arg1 * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0x3ec862a8
    /// @custom:signature   hatchEggs(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hatchEggs(address arg0) public view {
        require(bytes1(initialized));
        address var_a = address(msg.sender);
        if (address(storage_map_c[var_a])) {
            if (address(storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (!storage_map_c[var_a] > block.timestamp) {
                    if (EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a])) {
                        var_a = address(msg.sender);
                        if (EGGS_TO_HATCH_1SHRIMP) {
                            if (EGGS_TO_HATCH_1SHRIMP) {
                                if (((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) / EGGS_TO_HATCH_1SHRIMP) == storage_map_c[var_a]) {
                                    if (!((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a]) < storage_map_c[var_a]) {
                                        if (EGGS_TO_HATCH_1SHRIMP) {
                                            var_a = address(msg.sender);
                                            if (address(storage_map_c[var_a]) == (address(msg.sender))) {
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
    
    /// @custom:selector    0x8e316327
    /// @custom:signature   calculateEggSell(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateEggSell(uint256 arg0) public view {
        if (store_e) {
            if (store_e) {
                if (((address(this).balance * store_e) / store_e) == (address(this).balance)) {
                    if (store_e) {
                        if (store_e) {
                            if (((marketEggs * store_e) / store_e) == marketEggs) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (marketEggs * store_e)) < (marketEggs * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0x98a26497
    /// @custom:signature   payCeo() public payable
    function payCeo() public payable {
        require(address(initialized / 0x0100) == (address(msg.sender)));
        require(ceoDevfund > 0);
        (bool success, bytes memory ret0) = address(initialized / 0x0100).transfer(ceoDevfund);
        ceoDevfund = 0;
    }
    
    /// @custom:selector    0x7e56fde5
    /// @custom:signature   calculateEggBuySimple(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateEggBuySimple(uint256 arg0) public view {
        if (store_e) {
            if (store_e) {
                if (((marketEggs * store_e) / store_e) == marketEggs) {
                    if (store_e) {
                        if (store_e) {
                            if (((address(this).balance * store_e) / store_e) == (address(this).balance)) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (address(this).balance * store_e)) < (address(this).balance * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0x229824c4
    /// @custom:signature   calculateTrade(uint256 arg0, uint256 arg1, uint256 arg2) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function calculateTrade(uint256 arg0, uint256 arg1, uint256 arg2) public view {
        if (store_e) {
            if (store_e) {
                if (((arg2 * store_e) / store_e) == arg2) {
                    if (store_e) {
                        if (store_e) {
                            if (((arg1 * store_e) / store_e) == arg1) {
                                if (store_f) {
                                    if (store_f) {
                                        if (((arg0 * store_f) / store_f) == arg0) {
                                            if (!((arg0 * store_f) + (arg1 * store_e)) < (arg1 * store_e)) {
                                                if (arg0) {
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
    
    /// @custom:selector    0xd7c8843b
    /// @custom:signature   getEggsSinceLastHatch(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getEggsSinceLastHatch(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(arg0);
                if (EGGS_TO_HATCH_1SHRIMP) {
                    if (EGGS_TO_HATCH_1SHRIMP) {
                        if (((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) / EGGS_TO_HATCH_1SHRIMP) == storage_map_c[var_a]) {
                            return storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP;
                            return 0;
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xc2127e03
    /// @custom:signature   getMyShrimp() public view returns (uint256)
    function getMyShrimp() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x3955f0fe
    /// @custom:signature   sellEggs() public view
    function sellEggs() public view {
        require(bytes1(initialized));
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (EGGS_TO_HATCH_1SHRIMP) {
                    if (EGGS_TO_HATCH_1SHRIMP) {
                        if (((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) / EGGS_TO_HATCH_1SHRIMP) == storage_map_c[var_a]) {
                            if (!((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a]) < storage_map_c[var_a]) {
                                if (store_e) {
                                    if (store_e) {
                                        if (((address(this).balance * store_e) / store_e) == (address(this).balance)) {
                                            if (store_e) {
                                                if (store_e) {
                                                    if (((marketEggs * store_e) / store_e) == marketEggs) {
                                                        if (store_f) {
                                                            if (store_f) {
                                                                if ((((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a] * store_f) / store_f) == ((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a])) {
                                                                    if (!(((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a] * store_f) + (marketEggs * store_e)) < (marketEggs * store_e)) {
                                                                        if ((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a]) {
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
    
    /// @custom:selector    0x72670361
    /// @custom:signature   claimedEggs(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function claimedEggs(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x7e2cb974
    /// @custom:signature   hatcheryShrimp(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hatcheryShrimp(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   referrals(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function referrals(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_i[var_b]);
    }
    
    /// @custom:selector    0x467ece79
    /// @custom:signature   lastHatch(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lastHatch(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
}