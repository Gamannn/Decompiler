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
    string public constant unresolved_06fdde03 = "empowr orange";
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "EMPRO";
    
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    bool public unresolved_8aa99826;
    uint256 public unresolved_18160ddd;
    
    event Event_83007cef();
    event Event_8c5be1e5();
    event Event_0307f82a();
    event Event_ddf252ad();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_a[var_a]));
        require(bytes1(unresolved_8aa99826 / 0x010000000000000000000000000000000000000000));
        var_a = address(msg.sender);
        require(storage_map_a[var_a] < arg1);
        require(storage_map_a[var_a] < arg1);
        return 0;
        var_c = arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = var_c + storage_map_a[var_a];
        return 0x01;
        var_a = address(arg0);
        require(!(storage_map_a[var_a] + arg1) > storage_map_a[var_a]);
        var_c = arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = var_c + storage_map_a[var_a];
        return 0x01;
        return 0;
    }
    
    /// @custom:selector    0x0730a322
    /// @custom:signature   Unresolved_0730a322(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_0730a322(address arg0, uint256 arg1, uint256 arg2) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        require(address(this).balance < arg1);
        require(!(address(this).balance) < arg1);
        require(!arg1 > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_83007cef(address(arg0), arg1);
        require(!arg2 > 0);
        address var_b = address(arg0);
        require((storage_map_c[var_b] + arg2) > storage_map_c[var_b]);
        var_b = address(this);
        storage_map_c[var_b] = storage_map_c[var_b] - arg2;
        var_b = address(arg0);
        storage_map_c[var_b] = arg2 + storage_map_c[var_b];
        emit Event_ddf252ad(address(this), address(arg0), arg2);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_a[var_a]));
        var_a = address(arg0);
        require(bytes1(storage_map_a[var_a]));
        require(!bytes1(storage_map_a[var_a]));
        require(bytes1(unresolved_8aa99826 / 0x010000000000000000000000000000000000000000));
        var_a = address(arg0);
        require(storage_map_a[var_a] < arg2);
        require(storage_map_a[var_a] < arg2);
        require(storage_map_a[var_a] < arg2);
        return 0;
        var_c = arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = var_c + storage_map_a[var_a];
        return 0x01;
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) > storage_map_a[var_a]);
        var_c = arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = var_c + storage_map_a[var_a];
        return 0x01;
        return 0;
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
    
    /// @custom:selector    0xb9c97a44
    /// @custom:signature   Unresolved_b9c97a44(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b9c97a44(address arg0) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = uint248(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x5daf8a71
    /// @custom:signature   Unresolved_5daf8a71(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_5daf8a71(uint256 arg0) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        address var_a = address(this);
        require(!storage_map_a[var_a] < arg0);
        unresolved_18160ddd = unresolved_18160ddd - arg0;
        var_a = address(this);
        storage_map_a[var_a] = storage_map_a[var_a] - arg0;
        emit Event_ddf252ad(address(this), 0, arg0);
    }
    
    /// @custom:selector    0x05297781
    /// @custom:signature   Unresolved_05297781(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_05297781(uint256 arg0) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        address var_a = address(this);
        require(!(storage_map_a[var_a] + arg0) < storage_map_a[var_a]);
        unresolved_18160ddd = arg0 + unresolved_18160ddd;
        var_a = address(this);
        storage_map_a[var_a] = arg0 + storage_map_a[var_a];
        emit Event_ddf252ad(0, address(this), arg0);
    }
    
    /// @custom:selector    0x8e3bd6fa
    /// @custom:signature   Unresolved_8e3bd6fa(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8e3bd6fa(uint256 arg0) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        unresolved_8aa99826 = (uint248(unresolved_8aa99826)) | (0x010000000000000000000000000000000000000000 * arg0);
    }
    
    /// @custom:selector    0x9445eb3a
    /// @custom:signature   Unresolved_9445eb3a() public
    function Unresolved_9445eb3a() public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        selfdestruct(address(unresolved_8aa99826));
    }
    
    /// @custom:selector    0xdd0860a8
    /// @custom:signature   Unresolved_dd0860a8(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd0860a8(address arg0) public view returns (bool) {
        return !(!(address(unresolved_8aa99826)) == (address(arg0)));
    }
    
    /// @custom:selector    0x858ac4d8
    /// @custom:signature   Unresolved_858ac4d8(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_858ac4d8(address arg0) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        unresolved_8aa99826 = (address(arg0)) | (uint96(unresolved_8aa99826));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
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
    
    /// @custom:selector    0x2e42b012
    /// @custom:signature   Unresolved_2e42b012(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2e42b012(address arg0) public {
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = 0x01 | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0x321de1d4
    /// @custom:signature   Unresolved_321de1d4(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_321de1d4(address arg0, uint256 arg1, uint256 arg2) public {
        uint256 var_a = var_a + ((0x20 * ((arg2 + 0x1f) / 0x20)) + 0x20);
        require(address(unresolved_8aa99826) == (address(msg.sender)));
        address var_d = address(this);
        require(storage_map_e[var_d] < arg1);
        require(!storage_map_e[var_d] < arg1);
        uint256 var_g = arg1;
        require(!bytes1(var_a.length));
        emit Event_0307f82a(address(arg0), arg1, 0x60, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_k));
        var_d = address(this);
        storage_map_e[var_d] = storage_map_e[var_d] - arg1;
        var_d = address(arg0);
        storage_map_e[var_d] = var_g + storage_map_e[var_d];
        var_f = arg1;
        emit Event_ddf252ad(address(this), address(arg0), arg1);
        emit Event_0307f82a(arg1, arg1, 0x60, var_a.length);
        var_d = address(this);
        storage_map_e[var_d] = storage_map_e[var_d] - arg1;
        var_d = address(arg0);
        storage_map_e[var_d] = var_f + storage_map_e[var_d];
        emit Event_ddf252ad(address(this), address(arg0), arg1);
        var_d = address(arg0);
        require((storage_map_e[var_d] + arg1) > storage_map_e[var_d]);
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]) {
            var_a = address(arg0);
            storage_map_a[var_a] = arg1 + storage_map_a[var_a];
            emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1 + storage_map_a[var_a]);
            return 0x01;
        }
    }
}