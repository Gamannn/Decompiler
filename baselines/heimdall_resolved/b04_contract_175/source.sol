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
    uint256 public constant MAX_SUPPLY = 20000000000000000000000000000;
    uint256 public constant INITIAL_SUPPLY = 20000000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_f;
    string public name;
    address public owner;
    mapping(bytes32 => bytes32) storage_map_b;
    string public symbol;
    uint256 public totalSupply;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(msg.sender) == 0), "SafeMath: subtraction overflow");
        require(!(address(arg0) == 0), "SafeMath: subtraction overflow");
        address var_a = address(msg.sender);
        require(!(arg1 > storage_map_b[var_a]), "SafeMath: subtraction overflow");
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!((storage_map_b[var_a] + arg1) < storage_map_b[var_a]), "SafeMath: addition overflow");
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x39509351
    /// @custom:signature   increaseAllowance(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseAllowance(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!((storage_map_b[var_a] + arg1) < storage_map_b[var_a]), "SafeMath: addition overflow");
        require(!(address(msg.sender) == 0), "ERC20: approve to the zero address");
        require(!(address(arg0) == 0), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Approval(address(msg.sender), address(arg0), storage_map_b[var_a] + arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x487bddf6
    /// @custom:signature   mintNew(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function mintNew(uint256 arg0) public view {
        require(address(msg.sender) == (address(owner / 0x0100)), "CIPX: Not the owner");
        require(!((totalSupply + arg0) < totalSupply), "SafeMath: addition overflow");
        require(!(0x409f9cbc7c4a04c220000000 < (totalSupply + arg0)), "CIPX: Can't have more token");
        require(!(address(msg.sender) == 0), "SafeMath: addition overflow");
        require(!((totalSupply + arg0) < totalSupply), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0xa457c2d7
    /// @custom:signature   decreaseAllowance(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function decreaseAllowance(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!(arg1 > storage_map_b[var_a]), "SafeMath: subtraction overflow");
        require(!(address(msg.sender) == 0), "ERC20: approve to the zero address");
        require(!(address(arg0) == 0), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        emit Approval(address(msg.sender), address(arg0), storage_map_b[var_a] - arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public {
        require(!(address(arg0) == 0), "SafeMath: subtraction overflow");
        require(!(address(arg1) == 0), "SafeMath: subtraction overflow");
        address var_a = address(arg0);
        require(!(arg2 > storage_map_b[var_a]), "SafeMath: subtraction overflow");
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!((storage_map_b[var_a] + arg2) < storage_map_b[var_a]), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x4782f779
    /// @custom:signature   withdrawETH(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdrawETH(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x0100)), "CIPX: Not the owner");
        require(!(address(this).balance < arg1), "CIPX: Amount not enough");
        require(!(address(arg0)) == 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x9e281a98
    /// @custom:signature   withdrawToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdrawToken(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x0100)), "CIPX: Not the owner");
        address var_f = address(this);
        require(!(storage_map_f[var_f] < arg1), "CIPX: Amount not enough");
        require(!(address(arg0) == 0), "SafeMath: subtraction overflow");
        require(!(address(this) == 0), "SafeMath: subtraction overflow");
        require(!(address(arg0) == 0), "SafeMath: subtraction overflow");
        var_f = address(this);
        require(!(arg1 > storage_map_f[var_f]), "SafeMath: subtraction overflow");
        var_f = address(this);
        storage_map_f[var_f] = storage_map_f[var_f] - arg1;
        var_f = address(arg0);
        require(!((storage_map_f[var_f] + arg1) < storage_map_f[var_f]), "SafeMath: addition overflow");
        var_f = address(arg0);
        storage_map_f[var_f] = storage_map_f[var_f] + arg1;
        emit Transfer(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(msg.sender) == 0), "ERC20: approve to the zero address");
        require(!(address(arg0) == 0), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)), "CIPX: Not the owner");
        require(address(arg0) == 0);
        owner = (address(arg0) * 0x0100) | (uint96(owner));
    }
}