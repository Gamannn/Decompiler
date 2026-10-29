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
    address public owner;
    address public wallet;
    address public jackpot;
    uint256 store_e;
    bytes32 store_i;
    address public pendingOwner;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public getCurrentRound;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0xd1d16834
    /// @custom:signature   changeJackpot(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeJackpot(address arg0) public {
        require(msg.sender == (address(owner)));
        jackpot = (address(arg0)) | (uint96(jackpot));
    }
    
    /// @custom:selector    0x626a99a8
    /// @custom:signature   changeRoundTime(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeRoundTime(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        store_e = arg0;
    }
    
    /// @custom:selector    0xa2fb1175
    /// @custom:signature   winners(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function winners(uint256 arg0) public view returns (address) {
        uint256 var_b = arg0;
        return address(storage_map_f[var_b]);
    }
    
    /// @custom:selector    0x4e71e0c8
    /// @custom:signature   claimOwnership() public
    function claimOwnership() public {
        require(msg.sender == (address(pendingOwner)));
        emit OwnershipTransferred(address(owner), address(pendingOwner));
        owner = (address(pendingOwner)) | (uint96(owner));
        pendingOwner = uint96(pendingOwner);
    }
    
    /// @custom:selector    0x4129b2c9
    /// @custom:signature   getWinner(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getWinner(uint256 arg0) public view returns (address) {
        uint256 var_a = arg0;
        require(!address(storage_map_h[var_a]));
        var_a = arg0;
        return address(storage_map_h[var_a]);
        return address(owner);
    }
    
    /// @custom:selector    0x8aa5b2c3
    /// @custom:signature   changeStartTime(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeStartTime(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        getCurrentRound = arg0;
    }
    
    /// @custom:selector    0x3ff7d365
    /// @custom:signature   getRoundBalance(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getRoundBalance(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        return storage_map_h[var_a];
    }
    
    /// @custom:selector    0x2dcd4e41
    /// @custom:signature   getGain(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getGain(uint256 arg0) public {
        require(!getCurrentRound > block.timestamp);
        require(store_e);
        require(arg0 < ((block.timestamp - getCurrentRound) / store_e));
        uint256 var_a = arg0;
        require(!address(storage_map_h[var_a]));
        var_a = arg0;
        require(msg.sender == (address(storage_map_h[var_a])));
        var_a = arg0;
        storage_map_h[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_h[var_a]);
    }
    
    /// @custom:selector    0x4903b0d1
    /// @custom:signature   balances(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function balances(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0x98b9a2dc
    /// @custom:signature   changeWallet(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeWallet(address arg0) public {
        require(msg.sender == (address(owner)));
        wallet = (address(arg0)) | (uint96(wallet));
    }
    
    /// @custom:selector    0x776e831b
    /// @custom:signature   getRoundByTime(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getRoundByTime(uint256 arg0) public view returns (uint256) {
        require(!getCurrentRound > arg0);
        require(store_e);
        return (arg0 - getCurrentRound) / store_e;
    }
    
    /// @custom:selector    0xc07904ac
    /// @custom:signature   setBet(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setBet(address arg0) public payable {
        require(!msg.value < store_i);
        require(!getCurrentRound > block.timestamp);
        require(store_e);
        require(msg.value);
        require(msg.value);
        require(((0x14 * msg.value) / msg.value) == 0x14);
        require(0x64);
        require(msg.value);
        require(msg.value);
        require(((0x0f * msg.value) / msg.value) == 0x0f);
        require(0x64);
        require(msg.value);
        require(msg.value);
        require(((0x0f * msg.value) / msg.value) == 0x0f);
        require(0x64);
        uint256 var_a = (block.timestamp - getCurrentRound) / store_e;
        storage_map_h[var_a] = (address(arg0)) | (uint96(storage_map_h[var_a]));
        require(!(msg.value + storage_map_h[var_a]) < storage_map_h[var_a]);
        require(!((0x14 * msg.value) / 0x64) > (msg.value + storage_map_h[var_a]));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        pendingOwner = (address(arg0)) | (uint96(pendingOwner));
    }
}