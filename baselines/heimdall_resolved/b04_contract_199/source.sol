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
    mapping(bytes32 => bytes32) storage_map_h;
    uint256 public marketEggs;
    bytes32 store_e;
    bool public initialized;
    uint256 public STARTING_CAT;
    mapping(bytes32 => bytes32) storage_map_c;
    bytes32 store_f;
    uint256 public EGGS_TO_HATCH_1Cat;
    
    
    /// @custom:selector    0x3b653755
    /// @custom:signature   seedMarket(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function seedMarket(uint256 arg0) public payable {
        require(marketEggs == 0);
        initialized = (0x01 * 0x01) | (uint248(initialized));
        marketEggs = arg0;
    }
    
    /// @custom:selector    0x43ce7422
    /// @custom:signature   getMyEggs() public view returns (uint256)
    function getMyEggs() public view returns (uint256) {
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (EGGS_TO_HATCH_1Cat < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                    if (!(storage_map_c[var_a] + 0) < storage_map_c[var_a]) {
                        return storage_map_c[var_a] + 0;
                        if (block.timestamp - storage_map_c[var_a]) {
                            if ((block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a] / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                                if (!EGGS_TO_HATCH_1Cat == 0) {
                                    if (EGGS_TO_HATCH_1Cat) {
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
        require(bytes1(initialized / 0x01));
        if (!msg.value > (address(this).balance)) {
            if (!store_e == 0) {
                if (store_e) {
                    if (((store_e * marketEggs) / store_e) == marketEggs) {
                        if (!store_e == 0) {
                            if (store_e) {
                                if (((store_e * (address(this).balance - msg.value)) / store_e) == (address(this).balance - msg.value)) {
                                    if (!store_f == 0) {
                                        if (store_f) {
                                            if (((store_f * msg.value) / store_f) == msg.value) {
                                                if (!((store_e * (address(this).balance - msg.value)) + (store_f * msg.value)) < (store_e * (address(this).balance - msg.value))) {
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
        if (!arg0 == 0) {
            if (arg0) {
                if (((arg0 * 0x04) / arg0) == 0x04) {
                    if (0x64) {
                        return (arg0 * 0x04) / 0x64;
                    }
                }
            }
        }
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
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * marketEggs) / store_e) == marketEggs) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * arg1) / store_e) == arg1) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * arg1) + (store_f * arg0)) < (store_e * arg1)) {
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
        require(bytes1(initialized / 0x01));
        address var_a = address(msg.sender);
        if (!(address(storage_map_c[var_a] / 0x01)) == 0) {
            if (!(address(storage_map_c[var_a] / 0x01)) == 0) {
                var_a = address(msg.sender);
                if (!storage_map_c[var_a] > block.timestamp) {
                    if (EGGS_TO_HATCH_1Cat < (block.timestamp - storage_map_c[var_a])) {
                        var_a = address(msg.sender);
                        if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                            if (!(storage_map_c[var_a] + 0) < storage_map_c[var_a]) {
                                if (EGGS_TO_HATCH_1Cat) {
                                    if (block.timestamp - storage_map_c[var_a]) {
                                        if ((block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a] / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                                            if (!EGGS_TO_HATCH_1Cat == 0) {
                                                if (EGGS_TO_HATCH_1Cat) {
                                                    var_a = address(msg.sender);
                                                    if (address(storage_map_c[var_a] / 0x01) == (address(msg.sender))) {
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
    
    /// @custom:selector    0x8e316327
    /// @custom:signature   calculateEggSell(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateEggSell(uint256 arg0) public view {
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * (address(this).balance)) / store_e) == (address(this).balance)) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * marketEggs) / store_e) == marketEggs) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * marketEggs) + (store_f * arg0)) < (store_e * marketEggs)) {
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
            if (EGGS_TO_HATCH_1Cat < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(arg0);
                if (!(block.timestamp - storage_map_c[var_a]) == 0) {
                    return 0;
                    if (block.timestamp - storage_map_c[var_a]) {
                        if ((block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a] / (block.timestamp - storage_map_c[var_a]) == storage_map_c[var_a]) {
                            return (block.timestamp - storage_map_c[var_a]) * storage_map_c[var_a];
                            if (!EGGS_TO_HATCH_1Cat == 0) {
                                if (EGGS_TO_HATCH_1Cat) {
                                    return 0;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x7e56fde5
    /// @custom:signature   calculateEggBuySimple(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateEggBuySimple(uint256 arg0) public view {
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * marketEggs) / store_e) == marketEggs) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * (address(this).balance)) / store_e) == (address(this).balance)) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * (address(this).balance)) + (store_f * arg0)) < (store_e * (address(this).balance))) {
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
        if (!store_e == 0) {
            if (store_e) {
                if (((store_e * arg2) / store_e) == arg2) {
                    if (!store_e == 0) {
                        if (store_e) {
                            if (((store_e * arg1) / store_e) == arg1) {
                                if (!store_f == 0) {
                                    if (store_f) {
                                        if (((store_f * arg0) / store_f) == arg0) {
                                            if (!((store_e * arg1) + (store_f * arg0)) < (store_e * arg1)) {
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
    
    /// @custom:selector    0xfc337f5a
    /// @custom:signature   getFreeCat() public
    function getFreeCat() public {
        require(bytes1(initialized / 0x01));
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = block.timestamp;
        var_a = address(msg.sender);
        storage_map_c[var_a] = STARTING_CAT;
    }
    
    /// @custom:selector    0x3955f0fe
    /// @custom:signature   sellEggs() public view
    function sellEggs() public view {
        require(bytes1(initialized / 0x01));
        var_a = address(msg.sender);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (EGGS_TO_HATCH_1Cat < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(msg.sender);
                if (!EGGS_TO_HATCH_1Cat == 0) {
                    if (EGGS_TO_HATCH_1Cat) {
                        if (((EGGS_TO_HATCH_1Cat * storage_map_c[var_a]) / EGGS_TO_HATCH_1Cat) == storage_map_c[var_a]) {
                            if (!(storage_map_c[var_a] + (EGGS_TO_HATCH_1Cat * storage_map_c[var_a])) < storage_map_c[var_a]) {
                                if (!store_e == 0) {
                                    if (store_e) {
                                        if (((store_e * (address(this).balance)) / store_e) == (address(this).balance)) {
                                            if (!store_e == 0) {
                                                if (store_e) {
                                                    if (((store_e * marketEggs) / store_e) == marketEggs) {
                                                        if (!store_f == 0) {
                                                            if (store_f) {
                                                                if (((store_f * (storage_map_c[var_a] + (EGGS_TO_HATCH_1Cat * storage_map_c[var_a]))) / store_f) == (storage_map_c[var_a] + (EGGS_TO_HATCH_1Cat * storage_map_c[var_a]))) {
                                                                    if (!((store_e * marketEggs) + (store_f * (storage_map_c[var_a] + (EGGS_TO_HATCH_1Cat * storage_map_c[var_a])))) < (store_e * marketEggs)) {
                                                                        if (storage_map_c[var_a] + (EGGS_TO_HATCH_1Cat * storage_map_c[var_a])) {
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
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   referrals(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function referrals(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_h[var_b] / 0x01);
    }
    
    /// @custom:selector    0xa87e8aad
    /// @custom:signature   getMyCat() public view returns (uint256)
    function getMyCat() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xb066fb34
    /// @custom:signature   hatcheryCat(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hatcheryCat(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x467ece79
    /// @custom:signature   lastHatch(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lastHatch(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
}