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
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    address public unresolved_65e17c9d;
    address public unresolved_893d20e8;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_f31174ee;
    
    event Event_cbf98511();
    event Event_dcbc1c05();
    
    /// @custom:selector    0x338b5dea
    /// @custom:signature   Unresolved_338b5dea(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_338b5dea(address arg0, uint256 arg1) public {
        var_a = address(msg.sender);
        require((arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
        require(!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        storage_map_a[var_a] = block.number;
        uint256 var_c = 0;
        address var_e = address(msg.sender);
        address var_f = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_c ether }Unresolved_23b872dd(var_e, var_f); // call
        require(var_h.length);
        var_a = address(msg.sender);
        emit Event_dcbc1c05(address(arg0), address(msg.sender), arg1, storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xd05c78da
    /// @custom:signature   Unresolved_d05c78da(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d05c78da(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(!arg0);
        require(arg0);
        require(((arg1 * arg0) / arg0) == arg1);
        return arg1 * arg0;
    }
    
    /// @custom:selector    0xa293d1e8
    /// @custom:signature   Unresolved_a293d1e8(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a293d1e8(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(!arg1 > arg0);
        return arg0 - arg1;
    }
    
    /// @custom:selector    0xf3fef3a3
    /// @custom:signature   Unresolved_f3fef3a3(address arg0, uint256 arg1) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_f3fef3a3(address arg0, uint256 arg1) public view {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.number);
        require(!(block.number - storage_map_a[var_a]) < unresolved_f31174ee);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] < arg1);
    }
    
    /// @custom:selector    0x3823d66c
    /// @custom:signature   Unresolved_3823d66c(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3823d66c(uint256 arg0) public view returns (bool) {
        uint256 var_b = arg0;
        return !(!bytes1(storage_map_e[var_b]));
    }
    
    /// @custom:selector    0xb12de559
    /// @custom:signature   Unresolved_b12de559(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b12de559(address arg0, uint256 arg1) public {
        require(address(unresolved_893d20e8) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a]));
        var_a = address(arg0);
        require(!arg1 < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        require(address(unresolved_893d20e8) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xf7213db6
    /// @custom:signature   Unresolved_f7213db6(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f7213db6(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x2295115b
    /// @custom:signature   Unresolved_2295115b(address arg0, uint256 arg1, address arg2, uint256 arg3, bool arg4, uint256 arg5, uint256 arg6, uint256 arg7) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["uint256", "bytes32", "int256"]
    /// @param              arg7 ["uint256", "bytes32", "int256"]
    function Unresolved_2295115b(address arg0, uint256 arg1, address arg2, uint256 arg3, bool arg4, uint256 arg5, uint256 arg6, uint256 arg7) public {
        require(address(unresolved_893d20e8) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a]));
        var_a = keccak256(var_h);
        require(!bytes1(storage_map_a[var_a]));
        var_a = keccak256(var_h);
        storage_map_a[var_a] = 0x01 | (uint248(storage_map_a[var_a]));
        address var_o = ecrecover(keccak256(var_h), bytes1(arg4), arg5, arg6);
        require(var_o);
        require(address(var_o) == (address(arg2)));
        require(!arg7 > 0xb1a2bc2ec50000);
        var_a = address(arg2);
        require(!storage_map_a[var_a] < arg1);
        var_a = address(arg2);
        require(!arg1 > storage_map_a[var_a]);
        var_a = address(arg2);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        if (!0xb1a2bc2ec50000) {
            require(!0xb1a2bc2ec50000);
            require(!0xb1a2bc2ec50000);
            require(0x0de0b6b3a7640000);
        }
        require(0xb1a2bc2ec50000);
        require(((arg1 * 0xb1a2bc2ec50000) / 0xb1a2bc2ec50000) == arg1);
        var_a = address(arg2);
        require(!storage_map_a[var_a] < arg1);
        require(address(unresolved_893d20e8) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x508493bc
    /// @custom:signature   Unresolved_508493bc(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_508493bc(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0xf7888aec
    /// @custom:signature   Unresolved_f7888aec(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f7888aec(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x0674763c
    /// @custom:signature   Unresolved_0674763c(uint256 arg0) public pure
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_0674763c(uint256 arg0) public pure {
        require(arg0);
    }
    
    /// @custom:selector    0x4b0bddd2
    /// @custom:signature   Unresolved_4b0bddd2(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4b0bddd2(address arg0, uint256 arg1) public {
        require(address(unresolved_893d20e8) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = arg1 | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xdd93c74a
    /// @custom:signature   Unresolved_dd93c74a(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_dd93c74a(uint256 arg0) public returns (bool) {
        require(address(unresolved_893d20e8) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a]));
        require(!arg0 > 0x0f4240);
        unresolved_f31174ee = arg0;
        return 0x01;
        require(address(unresolved_893d20e8) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   Unresolved_429b62e5(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_429b62e5(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_e[var_b]));
    }
    
    /// @custom:selector    0x254dcfe2
    /// @custom:signature   Unresolved_254dcfe2(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_254dcfe2(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x83dbb27b
    /// @custom:signature   Unresolved_83dbb27b(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_83dbb27b(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0xe6cb9013
    /// @custom:signature   Unresolved_e6cb9013(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e6cb9013(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require((arg1 + arg0) < arg0);
        require(!(arg1 + arg0) < arg0);
        return arg1 + arg0;
    }
    
    /// @custom:selector    0xef343588
    /// @custom:signature   Unresolved_ef343588() public
    function Unresolved_ef343588() public {
        var_a = var_a + 0x80;
        var_b = msg.data[452:580];
        require(address(unresolved_893d20e8) == (address(msg.sender)));
        address var_c = address(msg.sender);
        require(bytes1(storage_map_f[var_c]));
        var_c = address(var_e);
        require(!storage_map_f[var_c] > (var_f));
        var_a = 0x20 + var_a;
        address var_u = ecrecover(keccak256(var_b), bytes1(var_a.length), var_a.length, var_v);
        require(var_u);
        require(address(var_u) == (address(var_e)));
        var_a = 0x20 + var_a;
        address var_u = ecrecover(keccak256(var_b), bytes1(var_k), var_e, var_f);
        require(var_u);
        require(address(var_u) == (address(var_f)));
        var_c = keccak256(var_b);
        require(!bytes1(storage_map_f[var_c]));
        var_c = keccak256(var_b);
        storage_map_f[var_c] = 0x01 | (uint248(storage_map_f[var_c]));
        require(!(var_ab) > 0x016345785d8a0000);
        require(!(var_ad) > 0x016345785d8a0000);
        var_c = keccak256(var_b);
        require(var_af + storage_map_f[var_c] < storage_map_f[var_c]);
        require(!(var_af + storage_map_f[var_c]) < storage_map_f[var_c]);
        require(!(var_af + storage_map_f[var_c]) > var_a.length);
        var_c = address(var_f);
        require(!storage_map_f[var_c] < (var_w));
        require(!var_k);
        require(var_k);
        require(address(unresolved_893d20e8) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xd0e30db0
    /// @custom:signature   Unresolved_d0e30db0() public payable
    function Unresolved_d0e30db0() public payable {
        address var_a = address(msg.sender);
        require((msg.value + storage_map_a[var_a]) < storage_map_a[var_a]);
        require(!(msg.value + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = msg.value + storage_map_a[var_a];
        storage_map_a[var_a] = block.number;
        var_a = address(msg.sender);
        emit Event_dcbc1c05(0, address(msg.sender), msg.value, storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xd5813323
    /// @custom:signature   Unresolved_d5813323(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d5813323(uint256 arg0) public view returns (bool) {
        uint256 var_b = arg0;
        return !(!bytes1(storage_map_e[var_b]));
    }
    
    /// @custom:selector    0x13af4035
    /// @custom:signature   Unresolved_13af4035(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_13af4035(address arg0) public {
        require(address(unresolved_893d20e8) == (address(msg.sender)));
        emit Event_cbf98511(address(unresolved_893d20e8), address(arg0));
        unresolved_893d20e8 = (address(arg0)) | (uint96(unresolved_893d20e8));
    }
}