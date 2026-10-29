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
    uint256 public unresolved_09a8d3f5;
    uint256 public unresolved_313ce567;
    string public unresolved_06fdde03;
    uint256 public unresolved_2a62738b;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_18160ddd;
    address public unresolved_6bf82d74;
    string public unresolved_95d89b41;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_9d63848a;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_9d63848a = arg1 * (0x0a ** unresolved_313ce567);
        var_a = address(arg0);
        storage_map_f[var_a] = storage_map_f[var_a] + unresolved_9d63848a;
        var_a = address(unresolved_8da5cb5b / 0x01);
        storage_map_f[var_a] = storage_map_f[var_a] - unresolved_9d63848a;
        emit Event_ddf252ad(address(unresolved_8da5cb5b / 0x01), address(arg0), unresolved_9d63848a);
        return 0;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        unresolved_9d63848a = arg2 * (0x0a ** unresolved_313ce567);
        address var_a = address(arg0);
        require(storage_map_f[var_a] < unresolved_9d63848a);
        require(storage_map_f[var_a] < unresolved_9d63848a);
        require(!storage_map_f[var_a] < unresolved_9d63848a);
        var_a = address(arg0);
        storage_map_f[var_a] = storage_map_f[var_a] - unresolved_9d63848a;
        var_a = address(msg.sender);
        storage_map_f[var_a] = storage_map_f[var_a] - unresolved_9d63848a;
        var_a = address(arg1);
        storage_map_f[var_a] = storage_map_f[var_a] + unresolved_9d63848a;
        emit Event_ddf252ad(address(arg0), address(arg1), unresolved_9d63848a);
        return 0x01;
    }
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   Unresolved_9890220b() public
    function Unresolved_9890220b() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(unresolved_6bf82d74 / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0xcd7a2c3b
    /// @custom:signature   Unresolved_cd7a2c3b() public
    function Unresolved_cd7a2c3b() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        require(address(arg0) == 0);
        require(!(address(arg1)) == 0);
        var_a = address(arg1);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0xcf5ae516
    /// @custom:signature   Unresolved_cf5ae516() public
    function Unresolved_cf5ae516() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        unresolved_9d63848a = arg1 * (0x0a ** unresolved_313ce567);
        var_a = address(arg0);
        storage_map_f[var_a] = unresolved_9d63848a;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), unresolved_9d63848a);
        return 0x01;
    }
}