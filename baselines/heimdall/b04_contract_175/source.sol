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
    uint256 public constant unresolved_32cb6b0c = 20000000000000000000000000000;
    uint256 public constant unresolved_2ff2e9dc = 20000000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_f;
    string public unresolved_06fdde03;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_b;
    string public unresolved_95d89b41;
    uint256 public unresolved_18160ddd;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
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
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x39509351
    /// @custom:signature   Unresolved_39509351(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_39509351(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!((storage_map_b[var_a] + arg1) < storage_map_b[var_a]), "SafeMath: addition overflow");
        require(!(address(msg.sender) == 0), "ERC20: approve to the zero address");
        require(!(address(arg0) == 0), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_b[var_a] + arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x487bddf6
    /// @custom:signature   Unresolved_487bddf6(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_487bddf6(uint256 arg0) public view {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)), "CIPX: Not the owner");
        require(!((unresolved_18160ddd + arg0) < unresolved_18160ddd), "SafeMath: addition overflow");
        require(!(0x409f9cbc7c4a04c220000000 < (unresolved_18160ddd + arg0)), "CIPX: Can't have more token");
        require(!(address(msg.sender) == 0), "SafeMath: addition overflow");
        require(!((unresolved_18160ddd + arg0) < unresolved_18160ddd), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0xa457c2d7
    /// @custom:signature   Unresolved_a457c2d7(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a457c2d7(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!(arg1 > storage_map_b[var_a]), "SafeMath: subtraction overflow");
        require(!(address(msg.sender) == 0), "ERC20: approve to the zero address");
        require(!(address(arg0) == 0), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_b[var_a] - arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public {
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
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x4782f779
    /// @custom:signature   Unresolved_4782f779(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4782f779(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)), "CIPX: Not the owner");
        require(!(address(this).balance < arg1), "CIPX: Amount not enough");
        require(!(address(arg0)) == 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x9e281a98
    /// @custom:signature   Unresolved_9e281a98(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_9e281a98(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)), "CIPX: Not the owner");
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
        emit Event_ddf252ad(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(msg.sender) == 0), "ERC20: approve to the zero address");
        require(!(address(arg0) == 0), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)), "CIPX: Not the owner");
        require(address(arg0) == 0);
        unresolved_8da5cb5b = (address(arg0) * 0x0100) | (uint96(unresolved_8da5cb5b));
    }
}