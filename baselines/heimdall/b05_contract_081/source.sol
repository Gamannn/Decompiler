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
    bool public unresolved_313ce567;
    string public unresolved_95d89b41;
    string public unresolved_06fdde03;
    uint256 public unresolved_324f8ac9;
    address public unresolved_d373f4ee;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_32d76483;
    bool public unresolved_3381601e;
    uint256 public unresolved_44272b2f;
    uint256 public unresolved_18160ddd;
    address public unresolved_f2e62772;
    address public unresolved_661be157;
    bool public unresolved_ec78aa0f;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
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
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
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
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   Unresolved_66188463(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_66188463(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!arg1 > storage_map_b[var_a]) {
            var_a = address(arg0);
            storage_map_b[var_a] = 0;
            var_a = address(arg0);
            emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_b[var_a]);
            return 0x01;
            if (!arg1 > storage_map_b[var_a]) {
                var_a = address(arg0);
                storage_map_b[var_a] = storage_map_b[var_a] - arg1;
                var_a = address(arg0);
                emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_b[var_a]);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0xec8ac4d8
    /// @custom:signature   Unresolved_ec8ac4d8(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_ec8ac4d8(address arg0) public view {
        require(bytes1(unresolved_3381601e / 0x01));
        require(!(address(arg0)) == 0);
        require(!bytes1(unresolved_ec78aa0f / 0x010000000000000000000000000000000000000000));
        require(block.timestamp < unresolved_44272b2f);
        require(!block.timestamp < unresolved_44272b2f);
        require(!msg.value == 0);
        require(msg.value);
        require(((msg.value * unresolved_324f8ac9) / msg.value) == unresolved_324f8ac9);
        require(0x0de0b6b3a7640000);
        require(!block.timestamp > unresolved_32d76483);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x704b6c02
    /// @custom:signature   Unresolved_704b6c02(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_704b6c02(address arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_f2e62772 / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_f2e62772 = (address(arg0) * 0x01) | (uint96(unresolved_f2e62772));
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x0fdb1c10
    /// @custom:signature   Unresolved_0fdb1c10() public
    function Unresolved_0fdb1c10() public {
        require(address(msg.sender) == (address(unresolved_f2e62772 / 0x01)));
        require(address(msg.sender) == (address(unresolved_ec78aa0f / 0x01)));
        require(address(this).balance > 0);
        (bool success, bytes memory ret0) = address(unresolved_ec78aa0f / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x41ec2ec6
    /// @custom:signature   Unresolved_41ec2ec6(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_41ec2ec6(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_f2e62772 / 0x01)));
        unresolved_3381601e = (arg0 * 0x01) | (uint248(unresolved_3381601e));
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]) {
            var_a = address(arg0);
            storage_map_b[var_a] = storage_map_b[var_a] + arg1;
            var_a = address(arg0);
            emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_b[var_a]);
            return 0x01;
        }
    }
}