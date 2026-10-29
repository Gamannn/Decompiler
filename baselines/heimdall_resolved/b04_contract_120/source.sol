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
    address store_j;
    mapping(bytes32 => bytes32) storage_map_h;
    address public winer;
    address public teamAddress;
    uint256 public getSumOfPlayers;
    uint256 public blockNumber;
    uint256 public numberOfBlcokHash;
    uint256 public getLowPrice;
    bytes32 store_g;
    uint256 public blcokHash;
    mapping(bytes32 => bytes32) storage_map_l;
    uint256 public winerIndex;
    
    
    /// @custom:selector    0xf71d96cb
    /// @custom:signature   players(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function players(uint256 arg0) public view returns (address) {
        if (arg0 < store_g) {
            var_a = 0x01;
            return address(storage_map_h[var_a]);
        }
    }
    
    /// @custom:selector    0x65225665
    /// @custom:signature   getPlayerAddress(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getPlayerAddress(uint256 arg0) public view returns (address) {
        if (arg0 < store_g) {
            var_a = 0x01;
            return address(storage_map_h[var_a]);
        }
    }
    
    /// @custom:selector    0x81c648e2
    /// @custom:signature   betYours() public payable
    function betYours() public payable {
        require(!msg.value < getLowPrice);
        blcokHash = blockhash(blockNumber);
        numberOfBlcokHash = blockhash(blockNumber);
        require(!blockhash(blockNumber));
        store_g = 0x01 + store_g;
        var_a = 0x01;
        store_j = msg.sender | (uint96(store_j));
        getSumOfPlayers = var_a + store_g;
    }
    
    /// @custom:selector    0x134f1893
    /// @custom:signature   goWiner() public
    function goWiner() public {
        blcokHash = blockhash(blockNumber);
        numberOfBlcokHash = blockhash(blockNumber);
        require(blockhash(blockNumber));
        require(getSumOfPlayers);
        winerIndex = numberOfBlcokHash % getSumOfPlayers;
        require((numberOfBlcokHash % getSumOfPlayers) < store_g);
        var_a = 0x01;
        winer = (address(storage_map_l[var_a])) | (uint96(winer));
        (bool success, bytes memory ret0) = address(teamAddress).transfer(0x0a * (address(this).balance / 0x64));
        (bool success, bytes memory ret0) = address(winer).transfer(address(this).balance - (0x0a * (address(this).balance / 0x64)));
    }
}