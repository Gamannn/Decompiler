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
    mapping(bytes32 => bytes32) storage_map_l;
    mapping(bytes32 => bytes32) storage_map_c;
    bytes32 store_f;
    uint256 public CurrentIceDelta;
    uint256 public CurrentGoldPrice;
    uint256 public CurrentDevFee;
    uint256 public marketEggs;
    address public GoldOwner;
    bool public initialized;
    uint256 public CurrentIcePrice;
    uint256 public STARTING_SHRIMP;
    bytes32 store_g;
    uint256 public CurrentGoldPercentIncrease;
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
                        var_a = msg.sender;
                        if (!storage_map_c[var_a]) {
                            if (!msg.sender == (address(GoldOwner))) {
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
        }
    }
    
    /// @custom:selector    0x4f74acfe
    /// @custom:signature   buyEggs() public view
    function buyEggs() public view {
        require(bytes1(initialized));
        if (!msg.value > address(this).balance) {
            if (store_f) {
                if (store_f) {
                    if (((marketEggs * store_f) / store_f) == marketEggs) {
                        if (store_f) {
                            if (store_f) {
                                if ((((address(this).balance - msg.value) * store_f) / store_f) == (address(this).balance - msg.value)) {
                                    if (store_g) {
                                        if (store_g) {
                                            if (((msg.value * store_g) / store_g) == msg.value) {
                                                if (!((msg.value * store_g) + ((address(this).balance - msg.value) * store_f)) < ((address(this).balance - msg.value) * store_f)) {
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
    
    /// @custom:selector    0x23b3c771
    /// @custom:signature   getFreeShrimp() public
    function getFreeShrimp() public {
        require(bytes1(initialized));
        address var_a = msg.sender;
        require(!storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = block.timestamp;
        storage_map_c[var_a] = STARTING_SHRIMP;
    }
    
    /// @custom:selector    0x26fd8422
    /// @custom:signature   calculateEggBuy(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function calculateEggBuy(uint256 arg0, uint256 arg1) public view {
        if (store_f) {
            if (store_f) {
                if (((marketEggs * store_f) / store_f) == marketEggs) {
                    if (store_f) {
                        if (store_f) {
                            if (((arg1 * store_f) / store_f) == arg1) {
                                if (store_g) {
                                    if (store_g) {
                                        if (((arg0 * store_g) / store_g) == arg0) {
                                            if (!((arg0 * store_g) + (arg1 * store_f)) < (arg1 * store_f)) {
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
    
    /// @custom:selector    0x7e56fde5
    /// @custom:signature   calculateEggBuySimple(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateEggBuySimple(uint256 arg0) public view {
        if (store_f) {
            if (store_f) {
                if (((marketEggs * store_f) / store_f) == marketEggs) {
                    if (store_f) {
                        if (store_f) {
                            if (((address(this).balance * store_f) / store_f) == address(this).balance) {
                                if (store_g) {
                                    if (store_g) {
                                        if (((arg0 * store_g) / store_g) == arg0) {
                                            if (!((arg0 * store_g) + (address(this).balance * store_f)) < (address(this).balance * store_f)) {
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
    
    /// @custom:selector    0x400ff9a4
    /// @custom:signature   BuyGold() public view
    function BuyGold() public view {
        require(bytes1(initialized));
        require(!msg.value < CurrentGoldPrice);
        if (!msg.sender == (address(GoldOwner))) {
            if (!msg.value > CurrentGoldPrice) {
                require(!msg.value > CurrentGoldPrice);
                require(CurrentGoldPrice);
                require(CurrentGoldPrice);
                require(((CurrentDevFee * CurrentGoldPrice) / CurrentGoldPrice) == CurrentDevFee);
                require(0x64);
                var_a = address(msg.sender);
                require(!((CurrentDevFee * CurrentGoldPrice) / 0x64) > CurrentGoldPrice);
                require(!storage_map_c[var_a] > block.timestamp);
                var_a = address(msg.sender);
                require(EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a]));
                require(EGGS_TO_HATCH_1SHRIMP);
                require(EGGS_TO_HATCH_1SHRIMP);
                require(((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) / EGGS_TO_HATCH_1SHRIMP) == storage_map_c[var_a]);
                var_a = msg.sender;
                require(!((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a]) < storage_map_c[var_a]);
                require(!bytes1(storage_map_c[var_a]));
            }
        }
    }
    
    /// @custom:selector    0x229824c4
    /// @custom:signature   calculateTrade(uint256 arg0, uint256 arg1, uint256 arg2) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function calculateTrade(uint256 arg0, uint256 arg1, uint256 arg2) public view {
        if (store_f) {
            if (store_f) {
                if (((arg2 * store_f) / store_f) == arg2) {
                    if (store_f) {
                        if (store_f) {
                            if (((arg1 * store_f) / store_f) == arg1) {
                                if (store_g) {
                                    if (store_g) {
                                        if (((arg0 * store_g) / store_g) == arg0) {
                                            if (!((arg0 * store_g) + (arg1 * store_f)) < (arg1 * store_f)) {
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
                                var_a = msg.sender;
                                if (!storage_map_c[var_a]) {
                                    if (!msg.sender == (address(GoldOwner))) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   referrals(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function referrals(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_l[var_b]);
    }
    
    /// @custom:selector    0x467ece79
    /// @custom:signature   lastHatch(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lastHatch(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_l[var_b];
    }
    
    /// @custom:selector    0x3bc0461a
    /// @custom:signature   devFee(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function devFee(uint256 arg0) public view returns (uint256) {
        if (arg0) {
            if (arg0) {
                if (((CurrentDevFee * arg0) / arg0) == CurrentDevFee) {
                    if (0x64) {
                        return (CurrentDevFee * arg0) / 0x64;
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
    
    /// @custom:selector    0x3ec862a8
    /// @custom:signature   hatchEggs(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hatchEggs(address arg0) public view {
        require(bytes1(initialized));
        address var_a = msg.sender;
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
                                        var_a = msg.sender;
                                        if (!storage_map_c[var_a]) {
                                            if (!msg.sender == (address(GoldOwner))) {
                                                if (EGGS_TO_HATCH_1SHRIMP) {
                                                    var_a = msg.sender;
                                                    if (address(storage_map_c[var_a]) == msg.sender) {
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
        if (store_f) {
            if (store_f) {
                if (((address(this).balance * store_f) / store_f) == (address(this).balance)) {
                    if (store_f) {
                        if (store_f) {
                            if (((marketEggs * store_f) / store_f) == marketEggs) {
                                if (store_g) {
                                    if (store_g) {
                                        if (((arg0 * store_g) / store_g) == arg0) {
                                            if (!((arg0 * store_g) + (marketEggs * store_f)) < (marketEggs * store_f)) {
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
    
    /// @custom:selector    0xec2c8fec
    /// @custom:signature   getEggsOff(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getEggsOff(address arg0) public view returns (uint256) {
        var_a = address(arg0);
        if (!storage_map_c[var_a] > block.timestamp) {
            if (EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a])) {
                var_a = address(arg0);
                if (EGGS_TO_HATCH_1SHRIMP) {
                    if (EGGS_TO_HATCH_1SHRIMP) {
                        if (((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) / EGGS_TO_HATCH_1SHRIMP) == storage_map_c[var_a]) {
                            if (!((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a]) < storage_map_c[var_a]) {
                                var_a = address(arg0);
                                if (!storage_map_c[var_a]) {
                                    if (!(address(GoldOwner)) == (address(arg0))) {
                                        return (storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a];
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xa82cb091
    /// @custom:signature   BuyDoubler() public view
    function BuyDoubler() public view {
        require(bytes1(initialized));
        require(!msg.value < CurrentIcePrice);
        if (!msg.value > CurrentIcePrice) {
            var_a = address(msg.sender);
            if (!storage_map_c[var_a] > block.timestamp) {
                if (EGGS_TO_HATCH_1SHRIMP < (block.timestamp - storage_map_c[var_a])) {
                    var_a = address(msg.sender);
                    if (EGGS_TO_HATCH_1SHRIMP) {
                        if (EGGS_TO_HATCH_1SHRIMP) {
                            if (((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) / EGGS_TO_HATCH_1SHRIMP) == storage_map_c[var_a]) {
                                if (!((storage_map_c[var_a] * EGGS_TO_HATCH_1SHRIMP) + storage_map_c[var_a]) < storage_map_c[var_a]) {
                                    var_a = msg.sender;
                                    if (!storage_map_c[var_a]) {
                                        if (!msg.sender == (address(GoldOwner))) {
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
    
    /// @custom:selector    0xc2127e03
    /// @custom:signature   getMyShrimp() public view returns (uint256)
    function getMyShrimp() public view returns (uint256) {
        address var_a = msg.sender;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x72670361
    /// @custom:signature   claimedEggs(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function claimedEggs(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_l[var_b];
    }
    
    /// @custom:selector    0x7e2cb974
    /// @custom:signature   hatcheryShrimp(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hatcheryShrimp(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_l[var_b];
    }
    
    /// @custom:selector    0x0329ab23
    /// @custom:signature   hasDoubler(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function hasDoubler(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_l[var_b]));
    }
}