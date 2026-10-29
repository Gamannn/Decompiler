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
    address public unresolved_d001425a;
    address public unresolved_da11f709;
    string public unresolved_95d89b41;
    uint256 public unresolved_786ef70a;
    uint256 public unresolved_ca5541c1;
    bool public unresolved_44f38756;
    uint256 public unresolved_18160ddd;
    bytes32 store_a;
    uint256 public unresolved_ea149ab5;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_662c16d0;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_402456c0;
    bool public unresolved_313ce567;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public unresolved_3f94904a;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   Unresolved_06fdde03() public view returns (string memory)
    function Unresolved_06fdde03() public view returns (string memory) {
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
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        if (!arg1 > storage_map_d[var_a]) {
            var_a = msg.sender;
            storage_map_d[var_a] = storage_map_d[var_a] - arg1;
            var_a = address(arg0);
            if (!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]) {
                var_a = address(arg0);
                storage_map_d[var_a] = arg1 + storage_map_d[var_a];
                emit Event_ddf252ad(msg.sender, address(arg0), arg1);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   Unresolved_7362377b() public
    function Unresolved_7362377b() public {
        require(msg.sender == (address(unresolved_da11f709)));
        require(msg.sender == (address(unresolved_d001425a)));
        require(!msg.sender == (address(unresolved_da11f709)));
        require(!msg.sender == (address(unresolved_d001425a)));
        (bool success, bytes memory ret0) = address(unresolved_d001425a).transfer(unresolved_ea149ab5);
        unresolved_ea149ab5 = 0;
        (bool success, bytes memory ret0) = address(unresolved_da11f709).transfer(unresolved_402456c0);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = msg.sender;
        var_a = address(arg0);
        if (!arg2 > storage_map_d[var_a]) {
            var_a = address(arg0);
            storage_map_d[var_a] = storage_map_d[var_a] - arg2;
            var_a = address(arg1);
            if (!(arg2 + storage_map_d[var_a]) < storage_map_d[var_a]) {
                var_a = address(arg1);
                storage_map_d[var_a] = arg2 + storage_map_d[var_a];
                if (!arg2 > storage_map_d[var_a]) {
                    var_a = msg.sender;
                    storage_map_d[var_a] = storage_map_d[var_a] - arg2;
                    emit Event_ddf252ad(address(arg0), address(arg1), arg2);
                    return 0x01;
                }
            }
        }
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   Unresolved_66188463(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_66188463(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!arg1 > storage_map_d[var_a]) {
            var_a = address(arg0);
            storage_map_d[var_a] = 0;
            var_a = address(arg0);
            emit Event_8c5be1e5(msg.sender, address(arg0), storage_map_d[var_a]);
            return 0x01;
            if (!arg1 > storage_map_d[var_a]) {
                var_a = address(arg0);
                storage_map_d[var_a] = storage_map_d[var_a] - arg1;
                var_a = address(arg0);
                emit Event_8c5be1e5(msg.sender, address(arg0), storage_map_d[var_a]);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x7b274afc
    /// @custom:signature   Unresolved_7b274afc() public
    function Unresolved_7b274afc() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_44f38756 = 0x02 | (uint248(unresolved_44f38756));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x89311e6f
    /// @custom:signature   Unresolved_89311e6f() public
    function Unresolved_89311e6f() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_44f38756 = 0x01 | (uint248(unresolved_44f38756));
    }
    
    /// @custom:selector    0xfaf5115f
    /// @custom:signature   Unresolved_faf5115f(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_faf5115f(address arg0, address arg1) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(!address(unresolved_da11f709));
        require(!address(unresolved_d001425a));
        require(address(arg0));
        require(address(arg1));
        unresolved_da11f709 = (address(arg0)) | (uint96(unresolved_da11f709));
        unresolved_d001425a = (address(arg1)) | (uint96(unresolved_d001425a));
        address var_a = address(arg0 | (uint96(unresolved_da11f709)));
        storage_map_d[var_a] = 0x056d3e117255b78c0000;
        var_a = address(unresolved_d001425a);
        storage_map_d[var_a] = 0x056d3e117255b78c0000;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!arg1);
        var_a = address(arg0);
        require(!storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]) {
            var_a = address(arg0);
            storage_map_d[var_a] = arg1 + storage_map_d[var_a];
            emit Event_8c5be1e5(msg.sender, address(arg0), arg1 + storage_map_d[var_a]);
            return 0x01;
        }
    }
}