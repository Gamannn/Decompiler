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
    string public symbol;
    string public name;
    uint256 public direct_drop_rate;
    address public direct_drop_address;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public direct_drop_range_end;
    bool public direct_drop_switch;
    uint256 public direct_drop_range_start;
    uint256 public totalSupply;
    address public admin_address;
    address public account_address;
    bool public direct_drop_range;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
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
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        address var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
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
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   decreaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function decreaseApproval(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!arg1 > storage_map_b[var_a]) {
            var_a = address(arg0);
            storage_map_b[var_a] = 0;
            var_a = address(arg0);
            emit Approval(address(msg.sender), address(arg0), storage_map_b[var_a]);
            return 0x01;
            if (!arg1 > storage_map_b[var_a]) {
                var_a = address(arg0);
                storage_map_b[var_a] = storage_map_b[var_a] - arg1;
                var_a = address(arg0);
                emit Approval(address(msg.sender), address(arg0), storage_map_b[var_a]);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0xec8ac4d8
    /// @custom:signature   buyTokens(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function buyTokens(address arg0) public view {
        require(bytes1(direct_drop_switch / 0x01));
        require(!(address(arg0)) == 0);
        require(!bytes1(direct_drop_range / 0x010000000000000000000000000000000000000000));
        require(block.timestamp < direct_drop_range_start);
        require(!block.timestamp < direct_drop_range_start);
        require(!msg.value == 0);
        require(msg.value);
        require(((msg.value * direct_drop_rate) / msg.value) == direct_drop_rate);
        require(0x0de0b6b3a7640000);
        require(!block.timestamp > direct_drop_range_end);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x704b6c02
    /// @custom:signature   setAdmin(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setAdmin(address arg0) public returns (bool) {
        require(address(msg.sender) == (address(admin_address / 0x01)));
        require(!(address(arg0)) == 0);
        admin_address = (address(arg0) * 0x01) | (uint96(admin_address));
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x0fdb1c10
    /// @custom:signature   withDraw() public
    function withDraw() public {
        require(address(msg.sender) == (address(admin_address / 0x01)));
        require(address(msg.sender) == (address(direct_drop_range / 0x01)));
        require(address(this).balance > 0);
        (bool success, bytes memory ret0) = address(direct_drop_range / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x41ec2ec6
    /// @custom:signature   Unresolved_41ec2ec6(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_41ec2ec6(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(admin_address / 0x01)));
        direct_drop_switch = (arg0 * 0x01) | (uint248(direct_drop_switch));
        return 0x01;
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
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   increaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseApproval(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]) {
            var_a = address(arg0);
            storage_map_b[var_a] = storage_map_b[var_a] + arg1;
            var_a = address(arg0);
            emit Approval(address(msg.sender), address(arg0), storage_map_b[var_a]);
            return 0x01;
        }
    }
}