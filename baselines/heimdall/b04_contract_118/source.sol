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
    string public constant unresolved_06fdde03 = "Bitron coin";
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "BTO";
    
    uint256 public unresolved_75b4d78c;
    uint256 public unresolved_dfb2866d;
    mapping(bytes32 => bytes32) storage_map_a;
    bytes32 store_e;
    bool public unresolved_c040e6b8;
    uint256 public unresolved_61f127dd;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_a393dc44;
    uint256 store_g;
    uint256 public unresolved_9329f2fe;
    bytes32 store_d;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] < arg1);
        require(!storage_map_a[var_a] < arg1);
        var_a = address(msg.sender);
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
    
    /// @custom:selector    0xd0169f4c
    /// @custom:signature   Unresolved_d0169f4c() public
    function Unresolved_d0169f4c() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!0 > 0x03);
        require(!(bytes1(unresolved_c040e6b8 / 0x01)) > 0x03);
        require(bytes1(unresolved_c040e6b8 / 0x01) == 0);
        if (!0x01 > 0x03) {
            unresolved_c040e6b8 = 0x01 | (uint248(unresolved_c040e6b8));
            store_d = (0 * 0x01) | (uint248(store_d));
            store_e = 0x108b2a2c28029094000000;
            address var_a = address(this);
            storage_map_a[var_a] = store_e;
            unresolved_9329f2fe = block.timestamp;
            store_g = unresolved_9329f2fe + 0x76a700;
            unresolved_61f127dd = 0x05;
            emit Event_ddf252ad(0, address(this), store_e);
        }
    }
    
    /// @custom:selector    0x02c3d7f6
    /// @custom:signature   Unresolved_02c3d7f6() public
    function Unresolved_02c3d7f6() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        if (!0x03 > 0x03) {
            unresolved_c040e6b8 = 0x03 | (uint248(unresolved_c040e6b8));
            var_a = address(unresolved_8da5cb5b / 0x01);
            if (!(storage_map_a[var_a] + storage_map_a[var_a]) < storage_map_a[var_a]) {
                var_a = address(unresolved_8da5cb5b / 0x01);
                storage_map_a[var_a] = storage_map_a[var_a] + storage_map_a[var_a];
                var_a = address(this);
                storage_map_a[var_a] = 0;
                emit Event_ddf252ad(address(this), address(unresolved_8da5cb5b / 0x01), storage_map_a[var_a]);
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        address var_a = address(arg0);
        require(storage_map_a[var_a] < arg2);
        require(storage_map_a[var_a] < arg2);
        require(!storage_map_a[var_a] < arg2);
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   Unresolved_9890220b() public
    function Unresolved_9890220b() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(store_d / 0x0100).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xcd7a2c3b
    /// @custom:signature   Unresolved_cd7a2c3b() public
    function Unresolved_cd7a2c3b() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        store_d = (0 * 0x01) | (uint248(store_d));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        require(address(arg0) == 0);
        require(!(address(arg1)) == 0);
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xcf5ae516
    /// @custom:signature   Unresolved_cf5ae516() public
    function Unresolved_cf5ae516() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        store_d = (0x01 * 0x01) | (uint248(store_d));
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        var_a = address(arg0);
        require(!(storage_map_a[var_a] + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + storage_map_a[var_a];
        var_a = address(unresolved_8da5cb5b / 0x01);
        storage_map_a[var_a] = 0;
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
        var_a = address(arg0);
        emit Event_ddf252ad(address(msg.sender), address(arg0), storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x0df12532
    /// @custom:signature   Unresolved_0df12532(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_0df12532(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_dfb2866d = arg0;
    }
}