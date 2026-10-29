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
    address public owner;
    bool public paused;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public totalSupply;
    string public name;
    
    event Freeze(address, uint256);
    event Approval(address, address, uint256);
    event Unfreeze(address, uint256);
    event Pause(address);
    event Unpause(address);
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   pause() public
    function pause() public {
        require(address(msg.sender) == (address(owner / 0x0100)), "no permission");
        require(address(msg.sender) == (address(paused / 0x01)), "no permission");
        paused = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(paused));
        emit Pause(address(msg.sender));
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        require(!(bytes1(paused / 0x010000000000000000000000000000000000000000)), "contract is paused");
        address var_f = address(msg.sender);
        require(!(storage_map_c[var_f] < arg0), "balance not enough");
        require(arg0 > 0);
        var_f = address(msg.sender);
        require(!arg0 > storage_map_c[var_f]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(bytes1(paused / 0x010000000000000000000000000000000000000000)), "contract is paused");
        require(!(address(arg0)) == 0);
        require(arg1 > 0);
        address var_f = address(msg.sender);
        require(storage_map_c[var_f] > arg1);
        var_f = address(arg0);
        require((storage_map_c[var_f] + arg1) > storage_map_c[var_f]);
        var_f = address(msg.sender);
        require(!arg1 > storage_map_c[var_f]);
        var_f = address(msg.sender);
        storage_map_c[var_f] = storage_map_c[var_f] - arg1;
        var_f = address(arg0);
        require(!(storage_map_c[var_f] + arg1) < storage_map_c[var_f]);
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x24bce60c
    /// @custom:signature   freeze(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function freeze(address arg0, uint256 arg1) public returns (bool) {
        require(!(bytes1(paused / 0x010000000000000000000000000000000000000000)), "contract is paused");
        require(address(msg.sender) == (address(owner / 0x0100)), "no permission");
        require(address(msg.sender) == (address(paused / 0x01)), "no permission");
        address var_f = address(arg0);
        require(!(storage_map_c[var_f] < arg1), "address balance not enough");
        require(arg1 > 0);
        var_f = address(arg0);
        require(!arg1 > storage_map_c[var_f]);
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] - arg1;
        var_f = address(arg0);
        require(!(storage_map_c[var_f] + arg1) < storage_map_c[var_f]);
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        emit Freeze(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x3bed33ce
    /// @custom:signature   withdrawEther(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawEther(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)), "no permission");
        (bool success, bytes memory ret0) = address(owner / 0x0100).transfer(arg0);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(bytes1(paused / 0x010000000000000000000000000000000000000000)), "contract is paused");
        require(!(address(arg1)) == 0);
        require(address(arg1) == (address(msg.sender)));
        require(arg2 > 0, "the balance of from address not enough");
        address var_f = address(arg0);
        require(!(storage_map_c[var_f] < arg2), "the balance of from address not enough");
        var_f = address(arg1);
        require(!(storage_map_c[var_f] + arg2) < storage_map_c[var_f]);
        var_f = address(msg.sender);
        require(!(arg2 > storage_map_c[var_f]), "from allowance not enough");
        var_f = address(arg0);
        require(!arg2 > storage_map_c[var_f]);
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] - arg2;
        var_f = address(arg1);
        require(!(storage_map_c[var_f] + arg2) < storage_map_c[var_f]);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + arg2;
        var_f = address(msg.sender);
        require(!arg2 > storage_map_c[var_f]);
        var_f = address(msg.sender);
        storage_map_c[var_f] = storage_map_c[var_f] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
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
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   unpause() public
    function unpause() public {
        require(address(msg.sender) == (address(owner / 0x0100)), "no permission");
        require(address(msg.sender) == (address(paused / 0x01)), "no permission");
        paused = (0 * 0x010000000000000000000000000000000000000000) | (uint248(paused));
        emit Unpause(address(msg.sender));
    }
    
    /// @custom:selector    0x7b46b80b
    /// @custom:signature   unfreeze(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function unfreeze(address arg0, uint256 arg1) public returns (bool) {
        require(!(bytes1(paused / 0x010000000000000000000000000000000000000000)), "contract is paused");
        require(address(msg.sender) == (address(owner / 0x0100)), "no permission");
        require(address(msg.sender) == (address(paused / 0x01)), "no permission");
        address var_f = address(arg0);
        require(!(storage_map_c[var_f] < arg1), "freeze balance not enough");
        require(arg1 > 0);
        var_f = address(arg0);
        require(!arg1 > storage_map_c[var_f]);
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] - arg1;
        var_f = address(arg0);
        require(!(storage_map_c[var_f] + arg1) < storage_map_c[var_f]);
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        emit Unfreeze(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!(bytes1(paused / 0x010000000000000000000000000000000000000000)), "contract is paused");
        require(arg1 > 0);
        var_f = address(arg0);
        storage_map_c[var_f] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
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