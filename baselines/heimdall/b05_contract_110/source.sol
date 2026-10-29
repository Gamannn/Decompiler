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
    mapping(bytes32 => bytes32) storage_map_h;
    uint256 public unresolved_b0f85a10;
    uint256 public unresolved_07cc6051;
    uint256 public unresolved_e67ad254;
    uint256 public unresolved_18160ddd;
    address public unresolved_a2ebb20b;
    bool public unresolved_313ce567;
    uint256 public unresolved_d211fe86;
    bytes32 store_a;
    uint256 public unresolved_b3b8c620;
    mapping(bytes32 => bytes32) storage_map_b;
    uint32 public unresolved_e779a8cf;
    uint256 public unresolved_e6136d84;
    address public unresolved_de28fc1d;
    string public unresolved_95d89b41;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Event_4a987bc3();
    event Event_cce6ff7d();
    event Event_8c5be1e5();
    event Event_ddf252ad();
    event Event_9b1bfa7f();
    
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
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(arg0);
        require((storage_map_d[var_a] + arg1) > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (arg1 + storage_map_d[var_a])));
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = msg.sender;
        require(!arg2 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg1);
        require((storage_map_d[var_a] + arg2) > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        storage_map_d[var_a] = arg2 + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (arg2 + storage_map_d[var_a])));
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x5d452201
    /// @custom:signature   Unresolved_5d452201() public payable
    function Unresolved_5d452201() public payable {
        require(block.timestamp < unresolved_e6136d84);
        require(!block.timestamp < unresolved_e6136d84);
        require(!((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567)))) / 0x0de0b6b3a7640000);
        address var_a = address(unresolved_de28fc1d);
        require(!((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000) > storage_map_d[var_a]);
        require(address(msg.sender));
        var_a = address(unresolved_de28fc1d);
        require(!((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000) > storage_map_d[var_a]);
        var_a = address(msg.sender);
        require(storage_map_d[var_a] + ((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000) > storage_map_d[var_a]);
        var_a = address(unresolved_de28fc1d);
        storage_map_d[var_a] = storage_map_d[var_a] - ((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000);
        storage_map_d[var_a] = ((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000) + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000) + storage_map_d[var_a])));
        emit Event_ddf252ad(address(unresolved_de28fc1d), address(msg.sender), ((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567)))) / 0x0de0b6b3a7640000);
        emit Event_4a987bc3(msg.sender, msg.value, ((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567)))) / 0x0de0b6b3a7640000);
        require((unresolved_b3b8c620 * msg.value) * (0x0a ** (bytes1(unresolved_313ce567))) / 0x0de0b6b3a7640000);
        require(!block.timestamp > unresolved_d211fe86);
    }
    
    /// @custom:selector    0xa3fe1ade
    /// @custom:signature   Unresolved_a3fe1ade(address arg0) public view returns (uint32)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a3fe1ade(address arg0) public view returns (uint32) {
        address var_b = address(arg0);
        return uint32(storage_map_h[var_b]);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        (bool success, bytes memory ret0) = address(unresolved_a2ebb20b).transfer(address(this).balance);
        emit Event_9b1bfa7f(msg.sender, address(unresolved_a2ebb20b), address(this).balance);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x3884d635
    /// @custom:signature   Unresolved_3884d635() public
    function Unresolved_3884d635() public {
        require(block.timestamp < unresolved_e67ad254);
        require(!block.timestamp < unresolved_e67ad254);
        require(!(uint32(unresolved_e779a8cf / 0x010000000000000000000000000000000000000000)) > 0);
        address var_a = msg.sender;
        require(uint32(storage_map_d[var_a]) < (uint32(unresolved_e779a8cf / 0x010000000000000000000000000000000000000000)));
        require(address(msg.sender));
        var_a = address(unresolved_e779a8cf);
        require(!unresolved_07cc6051 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        require((storage_map_d[var_a] + unresolved_07cc6051) > storage_map_d[var_a]);
        var_a = address(unresolved_e779a8cf);
        storage_map_d[var_a] = storage_map_d[var_a] - unresolved_07cc6051;
        storage_map_d[var_a] = unresolved_07cc6051 + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (unresolved_07cc6051 + storage_map_d[var_a])));
        emit Event_ddf252ad(address(unresolved_e779a8cf), address(msg.sender), unresolved_07cc6051);
        var_a = msg.sender;
        storage_map_d[var_a] = (uint32(storage_map_d[var_a] + 0x01)) | (uint224(storage_map_d[var_a]));
        emit Event_cce6ff7d(msg.sender, uint32((storage_map_d[var_a] + 0x01) | (uint224(storage_map_d[var_a]))), unresolved_07cc6051);
        require(!(uint32(unresolved_e779a8cf / 0x010000000000000000000000000000000000000000)) > 0);
        require(!block.timestamp > unresolved_b0f85a10);
    }
}