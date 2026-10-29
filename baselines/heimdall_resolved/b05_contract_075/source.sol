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
    mapping(bytes32 => bytes32) storage_map_g;
    string public name;
    uint256 public currentSupply;
    bytes public Supplies;
    address public owner;
    bool public decimals;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_d;
    mapping(bytes32 => bytes32) storage_map_f;
    
    event Pause();
    event Burn(address, uint256);
    event Approval(address, address, uint256);
    event Unpause();
    event FrozenFunds(address, bool);
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg0;
        currentSupply = currentSupply - arg0;
        emit Burn(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   pause() public returns (bool)
    function pause() public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        require((bytes1(owner / 0x010000000000000000000000000000000000000000)) == 0);
        owner = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        emit Pause();
        return 0x01;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require((bytes1(owner / 0x010000000000000000000000000000000000000000)) == 0);
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(arg0);
        require(!(storage_map_d[var_a] + arg1) < storage_map_d[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(arg0);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require((bytes1(owner / 0x010000000000000000000000000000000000000000)) == 0);
        var_d = address(arg0);
        storage_map_f[var_d] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   burnFrom(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function burnFrom(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        currentSupply = currentSupply - arg1;
        emit Burn(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require((bytes1(owner / 0x010000000000000000000000000000000000000000)) == 0);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        require(!(address(arg1)) == 0);
        var_a = address(arg0);
        require(!storage_map_d[var_a] < arg2);
        var_a = address(arg1);
        require(!(storage_map_d[var_a] + arg2) < storage_map_d[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(arg1);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        storage_map_d[var_a] = storage_map_d[var_a] + arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x79c65068
    /// @custom:signature   mintToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mintToken(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!Supplies < (currentSupply + arg1));
        address var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        currentSupply = currentSupply + arg1;
        emit Transfer(0, address(this), arg1);
        emit Transfer(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0xf26c159f
    /// @custom:signature   freezeAccount(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function freezeAccount(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(arg0);
        storage_map_d[var_a] = (0x01 * 0x01) | (uint248(storage_map_d[var_a]));
        emit FrozenFunds(address(arg0), 0x01);
    }
    
    /// @custom:selector    0x788649ea
    /// @custom:signature   unfreezeAccount(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function unfreezeAccount(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(arg0);
        storage_map_d[var_a] = (0 * 0x01) | (uint248(storage_map_d[var_a]));
        emit FrozenFunds(address(arg0), 0);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require((bytes1(owner / 0x010000000000000000000000000000000000000000)) == 0);
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   unpause() public returns (bool)
    function unpause() public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        require((bytes1(owner / 0x010000000000000000000000000000000000000000)) == 0x01);
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        emit Unpause();
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   frozenAccount(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function frozenAccount(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_g[var_b] / 0x01));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
}