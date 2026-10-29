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
    string public symbol;
    string public name;
    bool public tokenMintingEnabled;
    uint256 public buy;
    bool public decimals;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public totalSupply;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public sellPrice;
    address public owner;
    
    event Transfer(address, address, uint256);
    event LaunchContract(address, bool);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public view {
        require(!bytes1(tokenMintingEnabled / 0x01));
        require(arg1 > 0);
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_c[var_a]);
        require(!(storage_map_c[var_a] - arg1) < 0);
        var_a = address(arg0);
        require(!(storage_map_c[var_a] + arg1) < storage_map_c[var_a]);
        require((storage_map_c[var_a] + arg1) > 0);
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   sell(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function sell(uint256 arg0) public returns (uint256) {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a] < arg0);
        var_a = address(owner / 0x01);
        require(!(storage_map_c[var_a] + arg0) < storage_map_c[var_a]);
        var_a = address(owner / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + arg0;
        var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        require(!arg0 == 0);
        require(arg0);
        require(((arg0 * sellPrice) / arg0) == sellPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 * sellPrice);
        emit Transfer(address(msg.sender), address(owner / 0x01), arg0);
        return arg0 * sellPrice;
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   setPrices(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setPrices(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        sellPrice = arg0;
        buy = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x5f2ef12d
    /// @custom:signature   tokenFactory(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function tokenFactory(uint256 arg0) public view {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(bytes1(tokenMintingEnabled / 0x0100));
        require(arg0 > 0);
        require(!(totalSupply + arg0) < totalSupply);
        require((totalSupply + arg0) > 0);
    }
    
    /// @custom:selector    0x19d45a08
    /// @custom:signature   launchContract() public
    function launchContract() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!bytes1(tokenMintingEnabled / 0x010000));
        tokenMintingEnabled = (0 * 0x01) | (uint248(tokenMintingEnabled));
        tokenMintingEnabled = (0x01 * 0x0100) | (uint248(tokenMintingEnabled));
        tokenMintingEnabled = (0x01 * 0x010000) | (uint248(tokenMintingEnabled));
        emit LaunchContract(address(msg.sender), 0x01);
    }
    
    /// @custom:selector    0x8b1cc4f4
    /// @custom:signature   tokenBurner(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function tokenBurner(uint256 arg0) public view {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        require(!arg0 > totalSupply);
        require((totalSupply - arg0) > 0);
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] > arg0);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x853828b6
    /// @custom:signature   withdrawAll() public
    function withdrawAll() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
        return 0x01;
    }
}