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
    bool public unresolved_864e1827;
    mapping(bytes32 => bytes32) storage_map_b;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    string public unresolved_e21f37ce;
    
    event Event_f341246a();
    event Event_08b7c740();
    event Event_48a0ef50();
    event Event_dcbc1c05();
    
    /// @custom:selector    0x338b5dea
    /// @custom:signature   Unresolved_338b5dea(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_338b5dea(address arg0, uint256 arg1) public {
        require(bytes1(unresolved_864e1827 / 0x010000000000000000000000000000000000000000));
        require(address(arg0));
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        address var_d = address(this);
        uint256 var_e = arg1;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_23b872dd(var_c, var_d); // call
        require(var_f.length);
        var_g = address(msg.sender);
        require((arg1 + storage_map_b[var_g]) < storage_map_b[var_g]);
        require(!(arg1 + storage_map_b[var_g]) < storage_map_b[var_g]);
        var_g = address(msg.sender);
        storage_map_b[var_g] = var_e + storage_map_b[var_g];
        uint256 var_i = arg1;
        emit Event_dcbc1c05(address(arg0), address(msg.sender), arg1, var_i + storage_map_b[var_g]);
    }
    
    /// @custom:selector    0xeb30db7b
    /// @custom:signature   Unresolved_eb30db7b(uint256 arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9, uint256 arg10, uint256 arg11) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg7 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg8 ["uint256", "bytes32", "int256"]
    /// @param              arg9 ["uint256", "bytes32", "int256"]
    /// @param              arg10 ["uint256", "bytes32", "int256"]
    /// @param              arg11 ["uint256", "bytes32", "int256"]
    function Unresolved_eb30db7b(uint256 arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9, uint256 arg10, uint256 arg11) public {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg11 + 0x1f) / 0x20)));
        var_k = uint256(keccak256(var_m));
        require(bytes1(storage_map_c[var_k] / 0x01));
        require(!bytes1(storage_map_c[var_k] / 0x01));
        require(block.number > arg4);
        var_k = keccak256(var_m);
        require((arg10 + storage_map_c[var_k]) < storage_map_c[var_k]);
        require(!(arg10 + storage_map_c[var_k]) < storage_map_c[var_k]);
        require(!(arg10 + storage_map_c[var_k]) > arg1);
        var_k = address(msg.sender);
        require(!arg10 > storage_map_c[var_k]);
        var_k = address(msg.sender);
        storage_map_c[var_k] = storage_map_c[var_k] - arg10;
        var_k = address(arg6);
        require((arg10 + storage_map_c[var_k]) < storage_map_c[var_k]);
        require(!(arg10 + storage_map_c[var_k]) < storage_map_c[var_k]);
        var_k = address(arg6);
        storage_map_c[var_k] = arg10 + storage_map_c[var_k];
        var_k = address(arg6);
        require(!arg3);
        require(arg3);
        require(((arg10 * arg3) / arg3) == arg10);
        require(arg1);
        require(!block.number > arg4);
        address var_s = ecrecover(keccak256(var_m), bytes1(arg7), arg8, arg9);
        if (var_s) {
        }
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public {
        var_a = var_a;
        require(!storage_map_d[var_a] < arg0);
        var_a = var_a;
        require(!arg0 > storage_map_d[var_a]);
        var_a = var_a;
        storage_map_d[var_a] = storage_map_d[var_a] - arg0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
        var_a = var_a;
        emit Event_f341246a(0, address(msg.sender), arg0, storage_map_d[var_a]);
    }
    
    /// @custom:selector    0x0b927666
    /// @custom:signature   Unresolved_0b927666(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    function Unresolved_0b927666(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5) public {
        var_h = keccak256(var_j);
        storage_map_e[var_h] = 0x01 | (uint248(storage_map_e[var_h]));
        emit Event_08b7c740(address(arg0), arg1, address(arg2), arg3, arg4, arg5, address(msg.sender), keccak256(var_j));
    }
    
    /// @custom:selector    0x19774d43
    /// @custom:signature   Unresolved_19774d43(address arg0, uint256 arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_19774d43(address arg0, uint256 arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = arg1;
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xea769e97
    /// @custom:signature   Unresolved_ea769e97(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ea769e97(uint256 arg0) public {
        require(address(unresolved_864e1827) == (address(msg.sender)));
        unresolved_864e1827 = (arg0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_864e1827));
    }
    
    /// @custom:selector    0xd25d603c
    /// @custom:signature   Unresolved_d25d603c(uint256 arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, bool arg6, uint256 arg7, uint256 arg8, uint256 arg9) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg7 ["uint256", "bytes32", "int256"]
    /// @param              arg8 ["uint256", "bytes32", "int256"]
    /// @param              arg9 ["uint256", "bytes32", "int256"]
    function Unresolved_d25d603c(uint256 arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, bool arg6, uint256 arg7, uint256 arg8, uint256 arg9) public {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg9  + 0x1f) / 0x20)));
        var_k = keccak256(var_m);
        require(bytes1(storage_map_c[var_k]));
        var_a = 0x20 + var_a;
        address var_s = ecrecover(keccak256(var_m), bytes1(arg6), arg7, arg8);
        require(var_s);
        require(address(var_t) == (address(msg.sender)));
        var_k = uint256(keccak256(var_m));
        storage_map_c[var_k] = arg1;
        require(var_a.length == 0);
        require(!var_a.length > 0x20);
        require(!(var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) > 0x20);
        require(!bytes1(var_a.length));
        emit Event_48a0ef50(address(arg0), arg1, address(arg2), arg3, arg4, arg5, address(msg.sender), bytes1(arg6), uint256(arg7), uint256(arg8), uint256(keccak256(var_m)), (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + var_a)))))))))))) - var_a, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_ah));
        emit Event_48a0ef50(address(arg0), arg1, address(arg2), arg3, arg4, arg5, address(msg.sender), bytes1(arg6), uint256(arg7), uint256(arg8), uint256(keccak256(var_m)), (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + var_a)))))))))))) - var_a, var_a.length);
        require(bytes1(storage_map_c[var_k]));
    }
    
    /// @custom:selector    0x508493bc
    /// @custom:signature   Unresolved_508493bc(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_508493bc(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xab150226
    /// @custom:signature   Unresolved_ab150226() public view returns (bool)
    function Unresolved_ab150226() public view returns (bool) {
        require(address(unresolved_864e1827) == (address(msg.sender)));
        return 0x01;
    }
    
    /// @custom:selector    0xf7888aec
    /// @custom:signature   Unresolved_f7888aec(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f7888aec(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xbb5f4629
    /// @custom:signature   Unresolved_bb5f4629(address arg0, uint256 arg1) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_bb5f4629(address arg0, uint256 arg1) public view returns (bool) {
        address var_b = address(arg0);
        var_b = arg1;
        return !(!bytes1(storage_map_g[var_b]));
    }
    
    /// @custom:selector    0x9e281a98
    /// @custom:signature   Unresolved_9e281a98(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_9e281a98(address arg0, uint256 arg1) public {
        require(address(arg0));
        var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        uint256 var_c = 0;
        address var_e = address(msg.sender);
        uint256 var_f = arg1;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_c ether }Unresolved_a9059cbb(var_e, var_f); // call
        require(var_g.length);
        var_a = address(msg.sender);
        emit Event_f341246a(address(arg0), address(msg.sender), arg1, storage_map_d[var_a]);
    }
    
    /// @custom:selector    0x780f4987
    /// @custom:signature   Unresolved_780f4987(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_780f4987(uint256 arg0) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(address(unresolved_864e1827) == (address(msg.sender)));
        var_d = 0x01;
        if (0x1f < var_a.length) {
            unresolved_e21f37ce = var_d + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_e21f37ce)) - 0x01) & (unresolved_e21f37ce) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_864e1827) == (address(msg.sender)));
        unresolved_864e1827 = (address(arg0)) | (uint96(unresolved_864e1827));
    }
    
    /// @custom:selector    0xd0e30db0
    /// @custom:signature   Unresolved_d0e30db0() public payable
    function Unresolved_d0e30db0() public payable {
        require(bytes1(unresolved_864e1827 / 0x010000000000000000000000000000000000000000));
        var_a = var_a;
        require((msg.value + storage_map_d[var_a]) < storage_map_d[var_a]);
        require(!(msg.value + storage_map_d[var_a]) < storage_map_d[var_a]);
        var_a = var_a;
        storage_map_d[var_a] = msg.value + storage_map_d[var_a];
        uint256 var_e = msg.value;
        emit Event_dcbc1c05(0, address(msg.sender), msg.value, var_e + storage_map_d[var_a]);
    }
}