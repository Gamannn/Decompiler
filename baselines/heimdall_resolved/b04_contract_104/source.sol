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
    string public constant name = "preICO for HumansOnly.Network on ETH";
    uint256 public constant oneweek = 36028;
    uint256 public constant tokenSEEDcap = 800000000000000000000000;
    uint256 public constant tokenCreationRate = 1000;
    bytes public constant preICOregulations = 0xBytes([82, 101, 103, 117, 108, 97, 116, 105, 111, 110, 115, 32, 111, 102, 32, 73, 67, 79, 32, 97, 110, 100, 32, 112, 114, 101, 73, 67, 79, 32, 97, 110, 100, 32, 117, 115, 97, 103, 101, 32, 111, 102, 32, 116, 104, 105, 115, 32, 115, 109, 97, 114, 116, 99, 111, 110, 116, 114, 97, 99, 116, 32, 97, 114, 101, 32, 112, 114, 101, 115, 101, 110, 116, 32, 97, 116, 32, 119, 101, 98, 115, 105, 116, 101, 32, 32, 104, 117, 109, 97, 110, 115, 79, 110, 108, 121, 46, 110, 101, 116, 119, 111, 114, 107, 32, 97, 110, 100, 32, 98, 121, 32, 117, 115, 105, 110, 103, 32, 116, 104, 105, 115, 32, 115, 109, 97, 114, 116, 99, 111, 110, 116, 114, 97, 99, 116, 32, 121, 111, 117, 32, 99, 111, 109, 109, 105, 116, 32, 116, 104, 97, 116, 32, 121, 111, 117, 32, 97, 99, 99, 101, 112, 116, 32, 97, 110, 100, 32, 119, 105, 108, 108, 32, 102, 111, 108, 108, 111, 119, 32, 116, 104, 111, 115, 101, 32, 114, 117, 108, 101, 115]);
    uint256 public constant tokenCreationMinConversion = 1000000000000000000000;
    uint256 public constant oneday = 5138;
    uint256 public constant onehour = 218;
    uint256 public constant token18KstepCAP = 23800000000000000000000000;
    uint256 public constant decimals = 18;
    uint256 public constant tokenXstepCAP = 5800000000000000000000000;
    string public constant symbol = "HON";
    uint256 public constant tokenCreationCap = 283000000000000000000000000;
    
    bytes32 store_j;
    bool public funding;
    uint256 public totalMigrated;
    uint256 public fundingStartBlock;
    address public hon2backup;
    address public migrationMaster;
    uint256 public fundingEndBlock;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public blackFridayEndBlock;
    uint256 public totalSupply;
    
    event Transfer(address, address, uint256);
    event Refund(address, uint256);
    
    /// @custom:selector    0xcaecc5aa
    /// @custom:signature   turnrefund() public
    function turnrefund() public {
        require(address(msg.sender) == (address(funding / 0x01000000)));
        funding = ((!bytes1(funding / 0x0100)) * 0x0100) | (uint248(funding));
    }
    
    /// @custom:selector    0x6f766f20
    /// @custom:signature   refundTRA() public
    function refundTRA() public {
        require(bytes1(funding / 0x0100));
        var_a = address(msg.sender);
        require(!storage_map_c[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        totalSupply = totalSupply - storage_map_c[var_a];
        require(0x03e8);
        emit Refund(address(msg.sender), storage_map_c[var_a] / 0x03e8);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a] / 0x03e8);
    }
    
    /// @custom:selector    0x454b0608
    /// @custom:signature   migrate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function migrate(uint256 arg0) public {
        require(!bytes1(funding / 0x010000));
        require(!arg0 == 0);
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        totalSupply = totalSupply - arg0;
        totalMigrated = totalMigrated + arg0;
    }
    
    /// @custom:selector    0xf559417c
    /// @custom:signature   finalizebackup() public
    function finalizebackup() public {
        require(block.number > (fundingEndBlock + 0x2824));
        funding = (0 * 0x01) | (uint248(funding));
        (bool success, bytes memory ret0) = address(hon2backup / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x8e49a2c2
    /// @custom:signature   turnmigrate() public
    function turnmigrate() public {
        require(address(msg.sender) == (address(migrationMaster / 0x01)));
        funding = ((!bytes1(funding / 0x010000)) * 0x010000) | (uint248(funding));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(migrationMaster / 0x01)));
        require(!block.number < (fundingEndBlock + 0x011978));
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] < arg1);
        require(storage_map_c[var_a] < arg1);
        return 0;
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(!arg1 > 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        return 0;
        require(address(msg.sender) == (address(migrationMaster / 0x01)));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xeab5cd84
    /// @custom:signature   createHONtokens(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function createHONtokens(address arg0) public payable {
        require(bytes1(funding / 0x01));
        require(!block.number < fundingStartBlock);
        require(!block.number > fundingEndBlock);
        require(!msg.value == 0);
        require(0x03e8);
        require(!msg.value > ((0xea1794bd9c8ab0fb000000 - totalSupply) / 0x03e8));
        store_j = 0x03e8;
        require(!totalSupply < 0xa968163f0a57b4000000);
        require(!totalSupply > 0x04cc32a1490afbd9000000);
        store_j = 0x02ee;
        require(!totalSupply > 0x13afd895d373b12b000000);
        store_j = 0x02ee;
        require(!block.number < blackFridayEndBlock);
        store_j = store_j * 0x03;
        totalSupply = totalSupply + (msg.value * store_j);
        address var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + (msg.value * store_j);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + (msg.value * 0x03e8);
        emit Transfer(0, address(arg0), msg.value * store_j);
        require(0x64);
        totalSupply = totalSupply + (((msg.value * store_j) * 0x12) / 0x64);
        var_a = address(migrationMaster / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + (((msg.value * store_j) * 0x12) / 0x64);
        emit Transfer(0, address(migrationMaster / 0x01), ((msg.value * store_j) * 0x12) / 0x64);
    }
    
    /// @custom:selector    0xbe154a18
    /// @custom:signature   Partial8Transfer() public
    function Partial8Transfer() public {
        (bool success, bytes memory ret0) = address(funding / 0x01000000).transfer(address(this).balance - 0x016345785d8a0000);
    }
    
    /// @custom:selector    0x4bb278f3
    /// @custom:signature   finalize() public
    function finalize() public {
        require(!(address(msg.sender)) == (address(migrationMaster / 0x01)));
        require(!(address(msg.sender)) == (address(migrationMaster / 0x01)));
        require(address(msg.sender) == (address(migrationMaster / 0x01)));
        funding = (0 * 0x01) | (uint248(funding));
        (bool success, bytes memory ret0) = address(funding / 0x01000000).transfer(address(this).balance);
        totalSupply = totalSupply + (0xea1794bd9c8ab0fb000000 - totalSupply);
        address var_a = address(migrationMaster / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + (0xea1794bd9c8ab0fb000000 - totalSupply);
        emit Transfer(0, address(migrationMaster / 0x01), 0xea1794bd9c8ab0fb000000 - totalSupply);
    }
    
    /// @custom:selector    0x3667551c
    /// @custom:signature   Partial8Send() public
    function Partial8Send() public {
        require(address(msg.sender) == (address(funding / 0x01000000)));
        (bool success, bytes memory ret0) = address(funding / 0x01000000).transfer(address(this).balance - 0x0de0b6b3a7640000);
    }
}