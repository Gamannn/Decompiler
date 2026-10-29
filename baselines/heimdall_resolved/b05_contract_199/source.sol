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
    string public constant name = "DRIVER ETHEREUM";
    uint256 public constant decimals = 6;
    string public constant symbol = "DRETH";
    
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public BlockTime;
    uint256 public totalSupply;
    uint256 public Price;
    address store_h;
    address public owner;
    bytes32 store_d;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0x4ddd108a
    /// @custom:signature   money() public view returns (uint256)
    function money() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!msg.data.length < 0x44);
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        require(address(this) == (address(arg0)));
        var_a = address(arg0);
        require(!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        emit Transfer(msg.sender, address(arg0), arg1);
        return 0x01;
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        require(arg1);
        require(arg1);
        require(((Price * arg1) / arg1) == Price);
        require(!(Price * arg1) > address(this).balance);
        require(!totalSupply > arg1);
        require(totalSupply);
        require(!totalSupply == arg1);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(Price * arg1);
        return 0x01;
        require(totalSupply);
        Price = address(this).balance / totalSupply;
        require(address(this).balance / totalSupply);
        require(address(this).balance / totalSupply);
        require((0x66 * (address(this).balance / totalSupply)) / (address(this).balance / totalSupply) == 0x66);
        require(0x64);
        Price = (0x66 * (address(this).balance / totalSupply)) / 0x64;
        totalSupply = 0;
        store_d = 0;
        require(0x0708);
        require(!(block.timestamp / 0x0708) > BlockTime);
        emit Transfer(msg.sender, address(arg0), arg1);
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance - (Price * arg1));
    }
    
    /// @custom:selector    0xc384ce82
    /// @custom:signature   chartPrice(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function chartPrice(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xb1b2dfee
    /// @custom:signature   chartVolume(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function chartVolume(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!msg.data.length < 0x64);
        address var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        require(address(this) == (address(arg1)));
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        require(arg2);
        require(arg2);
        require(((Price * arg2) / arg2) == Price);
        require(!(Price * arg2) > address(this).balance);
        require(!totalSupply > arg2);
        require(totalSupply);
        require(!totalSupply == arg2);
        (bool success, bytes memory ret0) = address(arg0).transfer(Price * arg2);
        return 0x01;
        require(totalSupply);
        Price = address(this).balance / totalSupply;
        require(address(this).balance / totalSupply);
        require(address(this).balance / totalSupply);
        require((0x66 * (address(this).balance / totalSupply)) / (address(this).balance / totalSupply) == 0x66);
        require(0x64);
        Price = (0x66 * (address(this).balance / totalSupply)) / 0x64;
        totalSupply = 0;
        store_d = 0;
        require(0x0708);
        require(!(block.timestamp / 0x0708) > BlockTime);
        emit Transfer(address(arg0), address(arg1), arg2);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance - (Price * arg2));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xbd9b6d86
    /// @custom:signature   confirmOwner() public
    function confirmOwner() public {
        require(msg.sender == (address(store_h)));
        owner = (address(store_h)) | (uint96(owner));
        store_h = uint96(store_h);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(msg.sender == (address(owner)));
        require(address(arg0));
        store_h = (address(arg0)) | (uint96(store_h));
    }
}