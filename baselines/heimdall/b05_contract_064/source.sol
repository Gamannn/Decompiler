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
    string public constant unresolved_06fdde03 = "SOFIN";
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "SOFIN";
    uint256 public constant unresolved_8db1296d = 450000000000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_a;
    address public unresolved_4b8feb4f;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_84e3ac94;
    uint256 public unresolved_18160ddd;
    
    event Event_0f6798a5();
    event Event_8c5be1e5();
    event Event_ae5184fb();
    event Event_ddf252ad();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        require(arg0 > 0);
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xb597e784
    /// @custom:signature   Unresolved_b597e784(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b597e784(uint256 arg0) public {
        require(address(unresolved_8da5cb5b / 0x01) == (address(msg.sender)));
        unresolved_84e3ac94 = arg0;
    }
    
    /// @custom:selector    0xf0dda65c
    /// @custom:signature   Unresolved_f0dda65c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_f0dda65c(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b / 0x01) == (address(msg.sender)));
        require(arg1 == 0);
        require(arg1);
        require(((arg1 * 0x0de0b6b3a7640000) / arg1) == 0x0de0b6b3a7640000);
        require(!(unresolved_18160ddd + (arg1 * 0x0de0b6b3a7640000)) < unresolved_18160ddd);
        require(!0x01743b34e18439b502000000 < (unresolved_18160ddd + (arg1 * 0x0de0b6b3a7640000)));
        address var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + (arg1 * 0x0de0b6b3a7640000);
        unresolved_18160ddd = unresolved_18160ddd + (arg1 * 0x0de0b6b3a7640000);
        emit Event_0f6798a5(address(arg0), arg1 * 0x0de0b6b3a7640000);
        emit Event_ddf252ad(0, address(arg0), arg1 * 0x0de0b6b3a7640000);
        if (arg1 == 0) {
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        var_a = address(msg.sender);
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   Unresolved_66188463(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_66188463(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!arg1 > storage_map_a[var_a]) {
            var_a = address(arg0);
            storage_map_a[var_a] = 0;
            var_a = address(arg0);
            emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_a[var_a]);
            return 0x01;
            if (!arg1 > storage_map_a[var_a]) {
                var_a = address(arg0);
                storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                var_a = address(arg0);
                emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_a[var_a]);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x4bb278f3
    /// @custom:signature   Unresolved_4bb278f3() public
    function Unresolved_4bb278f3() public {
        require(address(unresolved_8da5cb5b / 0x01) == (address(msg.sender)));
        unresolved_8da5cb5b = (0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
        emit Event_ae5184fb();
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(unresolved_8da5cb5b / 0x01) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_4b8feb4f / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]) {
            var_a = address(arg0);
            storage_map_a[var_a] = storage_map_a[var_a] + arg1;
            var_a = address(arg0);
            emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_a[var_a]);
            return 0x01;
        }
    }
}