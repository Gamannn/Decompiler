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
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_e;
    string public unresolved_06fdde03;
    bytes32 store_c;
    address store_b;
    mapping(bytes32 => bytes32) storage_map_h;
    bool public unresolved_313ce567;
    uint256 store_f;
    string public unresolved_95d89b41;
    
    event Event_94bdb93b();
    event Event_ddf252ad();
    
    /// @custom:selector    0x64acdb77
    /// @custom:signature   Unresolved_64acdb77() public
    function Unresolved_64acdb77() public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        store_c = (0 * 0x01) | (uint248(store_c));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        if (!arg1 == 0) {
            address var_a = address(msg.sender);
            if (!storage_map_e[var_a] < arg1) {
                return 0;
                var_a = address(arg0);
                if (!(storage_map_e[var_a] + arg1) < storage_map_e[var_a]) {
                    return 0;
                    var_a = address(msg.sender);
                    storage_map_e[var_a] = storage_map_e[var_a] - arg1;
                    var_a = address(arg0);
                    storage_map_e[var_a] = storage_map_e[var_a] + arg1;
                    emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
                    return 0x01;
                    return 0;
                }
            }
        }
    }
    
    /// @custom:selector    0x0cd1812f
    /// @custom:signature   Unresolved_0cd1812f(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_0cd1812f(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0x8f580996
    /// @custom:signature   Unresolved_8f580996() public
    function Unresolved_8f580996() public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        store_c = (0x01 * 0x01) | (uint248(store_c));
    }
    
    /// @custom:selector    0x33287446
    /// @custom:signature   Unresolved_33287446(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_33287446(uint256 arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        store_f = arg0;
    }
    
    /// @custom:selector    0xb84c8246
    /// @custom:signature   Unresolved_b84c8246(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b84c8246(uint256 arg0) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(address(msg.sender) == (address(store_b / 0x01)));
        var_d = 0x02;
        if (0x1f < var_a.length) {
            unresolved_95d89b41 = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_95d89b41)) - 0x01) & (unresolved_95d89b41) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        store_b = (address(arg0) * 0x01) | (uint96(store_b));
    }
    
    /// @custom:selector    0xf8b2cb4f
    /// @custom:signature   Unresolved_f8b2cb4f(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f8b2cb4f(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_e[var_a];
    }
    
    /// @custom:selector    0x368b8772
    /// @custom:signature   Unresolved_368b8772(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_368b8772(uint256 arg0) public view {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        address var_d = address(msg.sender);
        require(!storage_map_h[var_d] < store_f);
        if (!var_a.length) {
            emit Event_94bdb93b(address(msg.sender), (0x20 + (0x20 + var_a)) - var_a, storage_map_h[var_d], var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_j));
            emit Event_94bdb93b(address(msg.sender), (0x20 + (0x20 + var_a)) - var_a, storage_map_h[var_d], var_a.length);
        }
    }
}