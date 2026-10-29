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
    mapping(bytes32 => bytes32) storage_map_e;
    bytes32 store_a;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public decimals;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public totalSupply;
    address public owner;
    
    event Freeze(address, uint256);
    event Transfer(address, address, uint256);
    event Unfreeze(address, uint256);
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   name() public view returns (string memory)
    function name() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                uint256 var_c = 0;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        address var_a = msg.sender;
        require(!arg0 > storage_map_c[var_a]);
        require(arg0 > 0);
        var_a = msg.sender;
        require(!arg0 > storage_map_c[var_a]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public {
        require(address(arg0));
        require(arg1 > 0);
        address var_a = msg.sender;
        require(!arg1 > storage_map_c[var_a]);
        var_a = address(arg0);
        require(!(storage_map_c[var_a] + arg1) < storage_map_c[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        require((arg1 + storage_map_c[var_a]) < storage_map_c[var_a]);
        require(!(arg1 + storage_map_c[var_a]) < storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = arg1 + storage_map_c[var_a];
        emit Transfer(msg.sender, address(arg0), arg1);
    }
    
    /// @custom:selector    0x6623fc46
    /// @custom:signature   unfreeze(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function unfreeze(uint256 arg0) public returns (bool) {
        address var_a = msg.sender;
        require(!arg0 > storage_map_c[var_a]);
        require(arg0 > 0);
        var_a = msg.sender;
        require(!arg0 > storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        require((arg0 + storage_map_c[var_a]) < storage_map_c[var_a]);
        require(!(arg0 + storage_map_c[var_a]) < storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = arg0 + storage_map_c[var_a];
        emit Unfreeze(msg.sender, arg0);
        return 0x01;
    }
    
    /// @custom:selector    0xd7a78db8
    /// @custom:signature   freeze(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function freeze(uint256 arg0) public returns (bool) {
        address var_a = msg.sender;
        require(!arg0 > storage_map_c[var_a]);
        require(arg0 > 0);
        var_a = msg.sender;
        require(!arg0 > storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        require((arg0 + storage_map_c[var_a]) < storage_map_c[var_a]);
        require(!(arg0 + storage_map_c[var_a]) < storage_map_c[var_a]);
        var_a = msg.sender;
        storage_map_c[var_a] = arg0 + storage_map_c[var_a];
        emit Freeze(msg.sender, arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public {
        require(address(arg1));
        require(arg2 > 0);
        address var_a = address(arg0);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(arg1);
        require(!(storage_map_c[var_a] + arg2) < storage_map_c[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(arg1);
        require((arg2 + storage_map_c[var_a]) < storage_map_c[var_a]);
        require(!(arg2 + storage_map_c[var_a]) < storage_map_c[var_a]);
    }
    
    /// @custom:selector    0x3bed33ce
    /// @custom:signature   withdrawEther(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawEther(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        (bool success, bytes memory ret0) = address(owner).transfer(arg0);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(arg1 > 0);
        var_a = address(arg0);
        storage_map_c[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xcd4217c1
    /// @custom:signature   freezeOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function freezeOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
}