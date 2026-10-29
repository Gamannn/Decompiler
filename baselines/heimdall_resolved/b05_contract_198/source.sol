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
    bool public isGameActive;
    uint256 public getSundownGraceTargetBlock;
    address store_o;
    address public getLastKicker;
    address store_p;
    bytes32 store_j;
    address store_k;
    mapping(bytes32 => bytes32) storage_map_n;
    bool public gameIsSundown;
    address store_h;
    uint256 public getNumberOfBlocksPerKick;
    uint256 public getGameIndex;
    uint256 public getCostToKick;
    address store_g;
    uint256 public getCurrentValue;
    
    event SecondKicker(uint256, address, uint256);
    event Withdraw(address, uint256);
    event LatestKicker(uint256, address, uint256, uint256);
    event FirstKicker(uint256, address, uint256);
    
    /// @custom:selector    0x8d5ceeca
    /// @custom:signature   checkShares(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkShares(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x52efea6e
    /// @custom:signature   clear() public
    function clear() public {
        require(!bytes1(gameIsSundown / 0x01));
        require(getSundownGraceTargetBlock == 0);
        require(!getSundownGraceTargetBlock < block.number);
        (bool success, bytes memory ret0) = address(store_g / 0x01).transfer(address(this).balance);
        if (getSundownGraceTargetBlock == 0) {
        }
    }
    
    /// @custom:selector    0x64d6a95f
    /// @custom:signature   changeGameParameters(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function changeGameParameters(uint256 arg0, uint256 arg1) public {
        require(!(address(msg.sender)) == (address(store_h / 0x01)));
        require(address(msg.sender) == (address(store_h / 0x01)));
        getCostToKick = arg0;
        getNumberOfBlocksPerKick = arg1;
    }
    
    /// @custom:selector    0x1efb17ee
    /// @custom:signature   changeHouseAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeHouseAddress(address arg0) public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        store_g = (address(arg0) * 0x01) | (uint96(store_g));
    }
    
    /// @custom:selector    0x16fef995
    /// @custom:signature   sundown() public
    function sundown() public {
        require(!(address(msg.sender)) == (address(store_h / 0x01)));
        require(address(msg.sender) == (address(store_h / 0x01)));
        gameIsSundown = (0x01 * 0x01) | (uint248(gameIsSundown));
        getSundownGraceTargetBlock = block.number + 0x0186a0;
    }
    
    /// @custom:selector    0x77e7ff41
    /// @custom:signature   kickTheCoin() public payable
    function kickTheCoin() public payable {
        require(!bytes1(gameIsSundown / 0x01));
        require(msg.value == getCostToKick);
        if (!getCurrentValue > 0) {
            if (!isGameActive < block.number) {
                store_j = store_j + 0x01;
                if (!store_j == 0x01) {
                    if (!store_j == 0x02) {
                        getCurrentValue = getCurrentValue + msg.value;
                        store_k = (address(msg.sender) * 0x01) | (uint96(store_k));
                        emit SecondKicker(getGameIndex, address(msg.sender), getCurrentValue);
                        getLastKicker = (address(msg.sender) * 0x01) | (uint96(getLastKicker));
                        isGameActive = block.number + getNumberOfBlocksPerKick;
                        emit LatestKicker(getGameIndex, address(msg.sender), getCurrentValue, isGameActive);
                        if (0x03e8) {
                            getCurrentValue = getCurrentValue + ((msg.value * 0x03b6) / 0x03e8);
                            if (0x03e8) {
                                address var_e = address(store_g / 0x01);
                                storage_map_n[var_e] = storage_map_n[var_e] + ((msg.value * 0x0a) / 0x03e8);
                                if (0x03e8) {
                                    var_e = address(store_o / 0x01);
                                    storage_map_n[var_e] = storage_map_n[var_e] + ((msg.value * 0x19) / 0x03e8);
                                    if (0x03e8) {
                                        var_e = address(store_k / 0x01);
                                        storage_map_n[var_e] = storage_map_n[var_e] + ((msg.value * 0x0f) / 0x03e8);
                                        getLastKicker = (address(msg.sender) * 0x01) | (uint96(getLastKicker));
                                        isGameActive = block.number + getNumberOfBlocksPerKick;
                                        emit LatestKicker(getGameIndex, address(msg.sender), getCurrentValue, isGameActive);
                                        getCurrentValue = msg.value;
                                        store_o = (address(msg.sender) * 0x01) | (uint96(store_o));
                                        emit FirstKicker(getGameIndex, address(msg.sender), getCurrentValue);
                                        getLastKicker = (address(msg.sender) * 0x01) | (uint96(getLastKicker));
                                        isGameActive = block.number + getNumberOfBlocksPerKick;
                                        emit LatestKicker(getGameIndex, address(msg.sender), getCurrentValue, isGameActive);
                                        getCurrentValue = 0;
                                        var_e = address(getLastKicker / 0x01);
                                        storage_map_n[var_e] = storage_map_n[var_e] + getCurrentValue;
                                        if (!getCurrentValue > 0) {
                                        }
                                    }
                                    if (!getCurrentValue > 0) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6fd902e1
    /// @custom:signature   getCurrentBlockNumber() public view returns (uint256)
    function getCurrentBlockNumber() public view returns (uint256) {
        return block.number;
    }
    
    /// @custom:selector    0x3e214e96
    /// @custom:signature   changeAirDroper(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeAirDroper(address arg0) public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        store_p = (address(arg0) * 0x01) | (uint96(store_p));
    }
    
    /// @custom:selector    0xcd18d5a4
    /// @custom:signature   airDrop(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function airDrop(address arg0) public payable {
        require(address(msg.sender) == (address(store_p / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(0x01);
        require(!msg.value > 0x01);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - 0x01);
    }
    
    /// @custom:selector    0xfb6d0e8f
    /// @custom:signature   pullShares(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function pullShares(address arg0) public {
        address var_a = address(arg0);
        require(!storage_map_a[var_a] == 0);
        var_a = address(arg0);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_a[var_a]);
        emit Withdraw(address(arg0), storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xfc06d2a6
    /// @custom:signature   sunrise() public
    function sunrise() public {
        require(!(address(msg.sender)) == (address(store_h / 0x01)));
        require(address(msg.sender) == (address(store_h / 0x01)));
        gameIsSundown = (0 * 0x01) | (uint248(gameIsSundown));
        getSundownGraceTargetBlock = 0;
    }
    
    /// @custom:selector    0x8d086da4
    /// @custom:signature   withdrawShares() public
    function withdrawShares() public {
        require(!getCurrentValue > 0);
        require(!isGameActive < block.number);
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
        emit Withdraw(address(msg.sender), storage_map_a[var_a]);
        getCurrentValue = 0;
        var_a = address(getLastKicker / 0x01);
        storage_map_a[var_a] = storage_map_a[var_a] + getCurrentValue;
        if (!getCurrentValue > 0) {
        }
        if (!getCurrentValue > 0) {
        }
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        store_h = (address(arg0) * 0x01) | (uint96(store_h));
    }
}