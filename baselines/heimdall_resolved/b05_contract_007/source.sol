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
    uint256 public constant LAND_ADDRESS = 251873783750765705780107537465947399526868561248;
    uint256 public constant VINE_CAPACITY_PER_LAND = 1000;
    uint256 public constant STARTING_VINES = 300;
    uint256 public constant GRAPE_SECS_TO_GROW_VINE = 86400;
    
    uint256 public marketGrapes;
    address public ceoWallet;
    bool public initialized;
    uint256 public grapesToProduceBottle;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public grapesToBuildWinery;
    
    
    /// @custom:selector    0x3b653755
    /// @custom:signature   seedMarket(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function seedMarket(uint256 arg0) public payable {
        require(!marketGrapes);
        initialized = 0x01 | (uint248(initialized));
        marketGrapes = arg0;
    }
    
    /// @custom:selector    0x5f7d35a9
    /// @custom:signature   vineyardVines(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function vineyardVines(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xc453cdd4
    /// @custom:signature   getMyVines() public view returns (uint256)
    function getMyVines() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xdd7db870
    /// @custom:signature   addFreeVineyard(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function addFreeVineyard(address arg0) public {
        require(bytes1(initialized));
        require(address(initialized / 0x0100) == (address(msg.sender)));
        address var_a = address(arg0);
        require(!storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = block.timestamp;
        storage_map_d[var_a] = 0x012c;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x03e8;
    }
    
    /// @custom:selector    0x0b86deb9
    /// @custom:signature   purchasedGrapes(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function purchasedGrapes(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xbf3b1101
    /// @custom:signature   transferWalletOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferWalletOwnership(address arg0) public {
        require(address(initialized / 0x0100) == (address(msg.sender)));
        require(address(arg0));
        ceoWallet = (address(arg0)) | (uint96(ceoWallet));
    }
    
    /// @custom:selector    0x3fdb372a
    /// @custom:signature   buildWinery() public view
    function buildWinery() public view {
        require(bytes1(initialized));
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] > storage_map_d[var_a]);
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x463c3347
    /// @custom:signature   getMyLandMultiplier() public view returns (uint256)
    function getMyLandMultiplier() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xd1df8b5a
    /// @custom:signature   wineProductionRate(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function wineProductionRate(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x8700522a
    /// @custom:signature   setLandProductionMultiplierCCUser(bytes32 arg0, address arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function setLandProductionMultiplierCCUser(bytes32 arg0, address arg1) public {
        require(address(initialized / 0x0100) == (address(msg.sender)));
        uint256 var_a = 0;
        uint256 var_c = arg0;
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }userToNumVillages(var_c); // call
        var_a = 0;
        var_c = arg0;
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }userToNumTowns(var_c); // call
        require(var_d.length);
        var_a = 0;
        var_c = arg0;
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }userToNumCities(var_c); // call
        if (var_d.length) {
            if (!0 < 0) {
                if (var_d.length) {
                    if (((0x09 * var_d.length) / var_d.length) == 0x09) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x229824c4
    /// @custom:signature   calculateTrade(uint256 arg0, uint256 arg1, uint256 arg2) public pure
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function calculateTrade(uint256 arg0, uint256 arg1, uint256 arg2) public pure {
        if (arg2) {
            if (arg2) {
                if (((0x2710 * arg2) / arg2) == 0x2710) {
                    if (arg1) {
                        if (arg1) {
                            if (((0x2710 * arg1) / arg1) == 0x2710) {
                                if (arg0) {
                                    if (arg0) {
                                        if (((0x1388 * arg0) / arg0) == 0x1388) {
                                            if (!((0x1388 * arg0) + (0x2710 * arg1)) < (0x2710 * arg1)) {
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
    
    /// @custom:selector    0xeab9eb2d
    /// @custom:signature   sellGrapes() public view
    function sellGrapes() public view {
        require(bytes1(initialized));
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x049948b0
    /// @custom:signature   getMyGrapes() public view
    function getMyGrapes() public view {
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x3632803f
    /// @custom:signature   calculateGrapeSell(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateGrapeSell(uint256 arg0) public view {
        if (address(this).balance) {
            if (marketGrapes) {
                if (marketGrapes) {
                    if (((0x2710 * marketGrapes) / marketGrapes) == 0x2710) {
                        if (arg0) {
                            if (arg0) {
                                if (((0x1388 * arg0) / arg0) == 0x1388) {
                                    if (!((0x1388 * arg0) + (0x2710 * marketGrapes)) < (0x2710 * marketGrapes)) {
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
    
    /// @custom:selector    0x9ca423b3
    /// @custom:signature   referrals(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function referrals(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_c[var_b]);
    }
    
    /// @custom:selector    0xbfaabb84
    /// @custom:signature   landMultiplier(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function landMultiplier(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xc12c202c
    /// @custom:signature   getGrapesSinceLastHarvest(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getGrapesSinceLastHarvest(address arg0) public view {
        address var_a = address(arg0);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(arg0);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6e4df96e
    /// @custom:signature   produceWine() public view
    function produceWine() public view {
        require(bytes1(initialized));
        var_a = address(msg.sender);
        if (!storage_map_d[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (!0x01 > storage_map_d[var_a]) {
                if (0x05) {
                    if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                        if (storage_map_d[var_a]) {
                            if (storage_map_d[var_a]) {
                                if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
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
                if (((0x03 * arg0) / arg0) == 0x03) {
                    if (0x64) {
                        return (0x03 * arg0) / 0x64;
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
    
    /// @custom:selector    0xeeca6df7
    /// @custom:signature   getFreeVines() public
    function getFreeVines() public {
        require(bytes1(initialized));
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = block.timestamp;
        storage_map_d[var_a] = 0x012c;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x01;
        storage_map_d[var_a] = 0x03e8;
    }
    
    /// @custom:selector    0x0c0e5f0d
    /// @custom:signature   calculateGrapeBuy(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function calculateGrapeBuy(uint256 arg0, uint256 arg1) public view {
        if (marketGrapes) {
            if (marketGrapes) {
                if (((0x2710 * marketGrapes) / marketGrapes) == 0x2710) {
                    if (arg1) {
                        if (arg1) {
                            if (((0x2710 * arg1) / arg1) == 0x2710) {
                                if (arg0) {
                                    if (arg0) {
                                        if (((0x1388 * arg0) / arg0) == 0x1388) {
                                            if (!((0x1388 * arg0) + (0x2710 * arg1)) < (0x2710 * arg1)) {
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
    
    /// @custom:selector    0x8ba8ffc6
    /// @custom:signature   buyGrapes() public view
    function buyGrapes() public view {
        require(bytes1(initialized));
        require(!msg.value > (address(this).balance));
        require(!msg.value > (address(this).balance - msg.value));
        if (!msg.value > (address(this).balance)) {
            if (marketGrapes) {
                if (marketGrapes) {
                    if (((0x2710 * marketGrapes) / marketGrapes) == 0x2710) {
                        if (address(this).balance - msg.value) {
                            if (msg.value) {
                                if (msg.value) {
                                    if (((0x1388 * msg.value) / msg.value) == 0x1388) {
                                        if (!((0x1388 * msg.value) + 0) < 0) {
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
    
    /// @custom:selector    0x2011f8db
    /// @custom:signature   totalVineCapacity(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function totalVineCapacity(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x868a8813
    /// @custom:signature   calculateGrapeBuySimple(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateGrapeBuySimple(uint256 arg0) public view {
        if (marketGrapes) {
            if (marketGrapes) {
                if (((0x2710 * marketGrapes) / marketGrapes) == 0x2710) {
                    if (address(this).balance) {
                        if (arg0) {
                            if (arg0) {
                                if (((0x1388 * arg0) / arg0) == 0x1388) {
                                    if (!((0x1388 * arg0) + 0) < 0) {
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
    
    /// @custom:selector    0x2009a059
    /// @custom:signature   setLandProductionMultiplier(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setLandProductionMultiplier(address arg0) public {
        uint256 var_a = 0;
        address var_c = address(arg0);
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }addressToNumVillages(var_c); // call
        var_a = 0;
        var_c = address(arg0);
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }addressToNumTowns(var_c); // call
        require(var_d.length);
        var_a = 0;
        var_c = address(arg0);
        require(address(store_g).code.length);
        (bool success, bytes memory ret0) = address(store_g).{ gas: gasleft() - 0x02c6, value: var_a ether }addressToNumCities(var_c); // call
        if (var_d.length) {
            if (!0 < 0) {
                if (var_d.length) {
                    if (((0x09 * var_d.length) / var_d.length) == 0x09) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x98e3d1d3
    /// @custom:signature   getWineProductionRate() public view returns (uint256)
    function getWineProductionRate() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xff727258
    /// @custom:signature   wineInCellar(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function wineInCellar(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x0e5c011e
    /// @custom:signature   harvest(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function harvest(address arg0) public view {
        require(bytes1(initialized));
        address var_a = address(msg.sender);
        if (address(storage_map_d[var_a])) {
            if (address(storage_map_d[var_a])) {
                var_a = address(msg.sender);
                if (!storage_map_d[var_a] > block.timestamp) {
                    var_a = address(msg.sender);
                    if (!0x01 > storage_map_d[var_a]) {
                        if (0x05) {
                            if (!(((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) < 0x01) {
                                if (storage_map_d[var_a]) {
                                    if (storage_map_d[var_a]) {
                                        if ((((storage_map_d[var_a] - 0x01) / 0x05) + 0x01) * storage_map_d[var_a] / storage_map_d[var_a] == (((storage_map_d[var_a] - 0x01) / 0x05) + 0x01)) {
                                            var_a = address(msg.sender);
                                            if (address(storage_map_d[var_a]) == (address(msg.sender))) {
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
    
    /// @custom:selector    0x486b9f88
    /// @custom:signature   lastHarvest(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lastHarvest(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xb085a5af
    /// @custom:signature   getMyWine() public view returns (uint256)
    function getMyWine() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_d[var_a];
    }
}