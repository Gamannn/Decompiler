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
    string public unresolved_06fdde03;
    uint256 public unresolved_771282f6;
    bytes public unresolved_1ad48bce;
    address public unresolved_8da5cb5b;
    bool public unresolved_313ce567;
    string public unresolved_95d89b41;
    mapping(bytes32 => bytes32) storage_map_d;
    mapping(bytes32 => bytes32) storage_map_f;
    
    event Event_6985a022();
    event Event_cc16f5db();
    event Event_8c5be1e5();
    event Event_7805862f();
    event Event_48335238();
    event Event_ddf252ad();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg0;
        unresolved_771282f6 = unresolved_771282f6 - arg0;
        emit Event_cc16f5db(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   Unresolved_8456cb59() public returns (bool)
    function Unresolved_8456cb59() public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require((bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000)) == 0);
        unresolved_8da5cb5b = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
        emit Event_6985a022();
        return 0x01;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require((bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000)) == 0);
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(arg0);
        require(!(storage_map_d[var_a] + arg1) < storage_map_d[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(arg0);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require((bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000)) == 0);
        var_d = address(arg0);
        storage_map_f[var_d] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        unresolved_771282f6 = unresolved_771282f6 - arg1;
        emit Event_cc16f5db(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require((bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000)) == 0);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        require(!(address(arg1)) == 0);
        var_a = address(arg0);
        require(!storage_map_d[var_a] < arg2);
        var_a = address(arg1);
        require(!(storage_map_d[var_a] + arg2) < storage_map_d[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(arg1);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        storage_map_d[var_a] = storage_map_d[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x79c65068
    /// @custom:signature   Unresolved_79c65068(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79c65068(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!unresolved_1ad48bce < (unresolved_771282f6 + arg1));
        address var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        unresolved_771282f6 = unresolved_771282f6 + arg1;
        emit Event_ddf252ad(0, address(this), arg1);
        emit Event_ddf252ad(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0xf26c159f
    /// @custom:signature   Unresolved_f26c159f(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f26c159f(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_d[var_a] = (0x01 * 0x01) | (uint248(storage_map_d[var_a]));
        emit Event_48335238(address(arg0), 0x01);
    }
    
    /// @custom:selector    0x788649ea
    /// @custom:signature   Unresolved_788649ea(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_788649ea(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_d[var_a] = (0 * 0x01) | (uint248(storage_map_d[var_a]));
        emit Event_48335238(address(arg0), 0);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require((bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000)) == 0);
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   Unresolved_3f4ba83a() public returns (bool)
    function Unresolved_3f4ba83a() public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require((bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000)) == 0x01);
        unresolved_8da5cb5b = (0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_8da5cb5b));
        emit Event_7805862f();
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   Unresolved_b414d4b6(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b414d4b6(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_g[var_b] / 0x01));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
}