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
    bool public decimals;
    string public name;
    uint256 public sellPrice;
    uint256 public totalSupply;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 store_e;
    uint256 store_g;
    uint256 public buyPrice;
    mapping(bytes32 => bytes32) storage_map_i;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_j;
    address public owner;
    
    event Burn(address, uint256);
    event Transfer(address, address, uint256);
    event FrozenFunds(address, bool);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        totalSupply = totalSupply - arg0;
        emit Burn(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x5eb38bef
    /// @custom:signature   setcommissionPer(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setcommissionPer(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        store_e = arg0;
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   buy() public payable
    function buy() public payable {
        require(address(msg.sender));
        address var_a = address(owner);
        require(!storage_map_b[var_a] < (buyPrice * msg.value));
        var_a = address(msg.sender);
        require(storage_map_b[var_a] + (buyPrice * msg.value) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (buyPrice * msg.value);
        var_a = address(owner);
        storage_map_b[var_a] = (((buyPrice * msg.value) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] + ((buyPrice * msg.value) - (((buyPrice * msg.value) * store_e) / 0x64));
        require(!(address(msg.sender).balance) < store_g);
        require(address(owner));
        var_a = address(msg.sender);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(msg.sender).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(msg.sender).balance))) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(msg.sender).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(msg.sender).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(msg.sender).balance))) - (((sellPrice * (store_g - (address(msg.sender).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        emit Transfer(address(owner), address(owner), ((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64);
        require(0x64);
        emit Transfer(address(owner), address(owner), (sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(sellPrice);
        (bool success, bytes memory ret0) = address(owner).transfer((sellPrice * (store_g - (address(owner).balance))) / sellPrice);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_b[var_a] + arg1) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(owner);
        storage_map_b[var_a] = ((arg1 * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + (arg1 - ((arg1 * store_e) / 0x64));
        require(!(address(arg0).balance) < store_g);
        require(address(owner));
        var_a = address(arg0);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(arg0).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(arg0).balance))) > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(arg0).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(arg0).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(arg0).balance))) - (((sellPrice * (store_g - (address(arg0).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        emit Transfer(address(owner), address(owner), ((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64);
        require(0x64);
        emit Transfer(address(owner), address(owner), (sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(sellPrice);
        (bool success, bytes memory ret0) = address(owner).transfer((sellPrice * (store_g - (address(owner).balance))) / sellPrice);
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + ((0x20 * ((arg2 + 0x1f) / 0x20)) + 0x20);
        var_d = address(arg0);
        storage_map_i[var_d] = arg1;
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }adfepixw(); // call
        return 0x01;
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   burnFrom(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function burnFrom(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        totalSupply = totalSupply - arg1;
        emit Burn(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_b[var_a] + arg2) > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg1);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(owner);
        storage_map_b[var_a] = ((arg2 * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + (arg2 - ((arg2 * store_e) / 0x64));
        require(!(address(arg1).balance) < store_g);
        require(address(owner));
        var_a = address(arg1);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(arg1).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(arg1).balance))) > storage_map_b[var_a]);
        var_a = address(arg1);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(arg1).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(arg1).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(arg1).balance))) - (((sellPrice * (store_g - (address(arg1).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        emit Transfer(address(owner), address(owner), ((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64);
        require(0x64);
        emit Transfer(address(owner), address(owner), (sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(sellPrice);
        (bool success, bytes memory ret0) = address(owner).transfer((sellPrice * (store_g - (address(owner).balance))) / sellPrice);
    }
    
    /// @custom:selector    0x0c08bf88
    /// @custom:signature   terminate() public
    function terminate() public {
        require(address(owner) == (address(msg.sender)));
        selfdestruct(address(owner));
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   setPrices(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setPrices(uint256 arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        sellPrice = arg0;
        buyPrice = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_j[var_b];
    }
    
    /// @custom:selector    0x79c65068
    /// @custom:signature   mintToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mintToken(address arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        totalSupply = arg1 + totalSupply;
        emit Transfer(0, address(this), arg1);
        emit Transfer(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0xe3ffc9a3
    /// @custom:signature   sendEtherToOwner() public
    function sendEtherToOwner() public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   sell(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function sell(uint256 arg0) public {
        require(sellPrice);
        require(!(address(this).balance) < (arg0 / sellPrice));
        require(address(owner));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg0);
        var_a = address(owner);
        require((storage_map_b[var_a] + arg0) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        var_a = address(owner);
        storage_map_b[var_a] = ((arg0 * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + (arg0 - ((arg0 * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        require(address(owner));
        var_a = address(owner);
        require(!storage_map_b[var_a] < (sellPrice * (store_g - (address(owner).balance))));
        var_a = address(owner);
        require(storage_map_b[var_a] + (sellPrice * (store_g - (address(owner).balance))) > storage_map_b[var_a]);
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] - (sellPrice * (store_g - (address(owner).balance)));
        var_a = address(owner);
        storage_map_b[var_a] = (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(owner);
        storage_map_b[var_a] = storage_map_b[var_a] + ((sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(!(address(owner).balance) < store_g);
        emit Transfer(address(owner), address(owner), ((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64);
        require(0x64);
        emit Transfer(address(owner), address(owner), (sellPrice * (store_g - (address(owner).balance))) - (((sellPrice * (store_g - (address(owner).balance))) * store_e) / 0x64));
        require(sellPrice);
        (bool success, bytes memory ret0) = address(owner).transfer((sellPrice * (store_g - (address(owner).balance))) / sellPrice);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_j[var_b];
    }
    
    /// @custom:selector    0xc91d956c
    /// @custom:signature   setMinBalance(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMinBalance(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        store_g = 0x038d7ea4c68000 * arg0;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   frozenAccount(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function frozenAccount(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_j[var_b]));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        if (!address(arg0)) {
            owner = (uint96(owner)) | (address(arg0));
        }
    }
    
    /// @custom:selector    0xe724529c
    /// @custom:signature   Unresolved_e724529c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e724529c(address arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 | (uint248(storage_map_b[var_a]));
        emit FrozenFunds(address(arg0), arg1);
    }
}