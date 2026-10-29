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
    bytes public constant topup = ;
    
    string public name;
    address public e93Contract;
    mapping(bytes32 => bytes32) storage_map_b;
    address public owner;
    bool public decimals;
    uint256 public totalSupply;
    uint256 public maxSupply;
    string public symbol;
    uint256 public RATE;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0x8b7afe2e
    /// @custom:signature   contractBalance() public view returns (uint256)
    function contractBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] < arg1);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(arg1 > 0);
    }
    
    /// @custom:selector    0x1af77842
    /// @custom:signature   setE93ContractAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setE93ContractAddress(address arg0) public {
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        e93Contract = (address(arg0) * 0x0100) | (uint96(e93Contract));
    }
    
    /// @custom:selector    0x43d726d6
    /// @custom:signature   close() public
    function close() public {
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        e93Contract = (0 * 0x01) | (uint248(e93Contract));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(storage_map_b[var_a] < arg2);
        require(storage_map_b[var_a] < arg2);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_b[var_a] + arg2) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
        require(arg2 > 0);
    }
    
    /// @custom:selector    0x8fb4b573
    /// @custom:signature   start(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function start(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(!(bytes1(owner / 0x01)) == 0);
        e93Contract = (0x01 * 0x01) | (uint248(e93Contract));
        maxSupply = arg0;
        RATE = arg1;
        owner = (0x01 * 0x01) | (uint248(owner));
        e93Contract = (0x01 * 0x01) | (uint248(e93Contract));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0xb145c013
    /// @custom:signature   checkPayout() public view returns (address)
    function checkPayout() public view returns (address) {
        address var_a = address(msg.sender);
        if (storage_map_b[var_a] == 0) {
            if (storage_map_b[var_a]) {
                if (storage_map_b[var_a] * (address(this).balance) / storage_map_b[var_a] == (address(this).balance)) {
                    if (maxSupply) {
                        return (storage_map_b[var_a] * (address(this).balance)) / maxSupply;
                        if (storage_map_b[var_a] == 0) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xb4427263
    /// @custom:signature   createTokens() public view
    function createTokens() public view {
        require(msg.value > 0);
        require((bytes1(e93Contract / 0x01)) == 0x01);
        require(msg.value == 0);
        require(msg.value);
        require(((msg.value * RATE) / msg.value) == RATE);
        require(!(totalSupply + (msg.value * RATE)) < totalSupply);
        require(!(totalSupply + (msg.value * RATE)) > maxSupply);
        require(!(totalSupply + (msg.value * RATE)) < totalSupply);
        require(!maxSupply > (totalSupply + (msg.value * RATE)));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] == 0);
        require(storage_map_b[var_a]);
        require(storage_map_b[var_a] * (address(this).balance) / storage_map_b[var_a] == (address(this).balance));
        require(maxSupply);
        var_a = address(msg.sender);
        require(!storage_map_b[var_a] > totalSupply);
        totalSupply = totalSupply - storage_map_b[var_a];
        var_a = address(msg.sender);
        storage_map_b[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_a] * (address(this).balance) / maxSupply);
        if (storage_map_b[var_a] == 0) {
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
}