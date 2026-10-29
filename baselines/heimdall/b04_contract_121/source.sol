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
    uint256 public unresolved_731c2f81;
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 public unresolved_57786394;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_65e17c9d;
    address public unresolved_f3412942;
    address public unresolved_f851a440;
    uint256 public unresolved_c281309e;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Event_f341246a();
    event Event_1e0b760c();
    event Event_3f7f2eda();
    event Event_dcbc1c05();
    
    /// @custom:selector    0x278b8c0e
    /// @custom:signature   Unresolved_278b8c0e(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, bool arg6, uint256 arg7, uint256 arg8) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg7 ["uint256", "bytes32", "int256"]
    /// @param              arg8 ["uint256", "bytes32", "int256"]
    function Unresolved_278b8c0e(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, bool arg6, uint256 arg7, uint256 arg8) public {
        bytes var_h = sha256(0x01000000000000000000000000 * (address(this)));
        require(var_h);
        require(!ret0.length < 0x20);
        var_i = uint256(var_k.length);
        require(bytes1(storage_map_a[var_i] / 0x01));
        require(bytes1(storage_map_a[var_i] / 0x01));
        var_i = uint256(var_k.length);
        storage_map_a[var_i] = arg1;
        emit Event_1e0b760c(address(arg0), arg1, address(arg2), arg3, arg4, arg5, address(msg.sender), bytes1(arg6), uint256(arg7), uint256(arg8));
        uint256 var_k = 0x20 + var_k;
        address var_v = ecrecover(uint256(keccak256(var_h)), bytes1(arg6), uint256(arg7), uint256(arg8));
        require(var_v);
        require(address(var_v) == (address(msg.sender)));
        var_i = uint256(var_k.length);
        storage_map_a[var_i] = arg1;
        emit Event_1e0b760c(address(arg0), arg1, address(arg2), arg3, arg4, arg5, address(msg.sender), bytes1(arg6), uint256(arg7), uint256(arg8));
    }
    
    /// @custom:selector    0x338b5dea
    /// @custom:signature   Unresolved_338b5dea(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_338b5dea(address arg0, uint256 arg1) public {
        require(!(address(arg0)) == 0);
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_e.length);
        var_f = address(msg.sender);
        require((storage_map_b[var_f] + arg1) < storage_map_b[var_f]);
        require(!(storage_map_b[var_f] + arg1) < storage_map_b[var_f]);
        var_f = address(msg.sender);
        storage_map_b[var_f] = storage_map_b[var_f] + arg1;
        var_f = address(msg.sender);
        emit Event_dcbc1c05(address(arg0), address(msg.sender), arg1, storage_map_b[var_f]);
    }
    
    /// @custom:selector    0xd0e30db0
    /// @custom:signature   Unresolved_d0e30db0() public payable
    function Unresolved_d0e30db0() public payable {
        var_a = address(msg.sender);
        require((storage_map_d[var_a] + msg.value) < storage_map_d[var_a]);
        require(!(storage_map_d[var_a] + msg.value) < storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] + msg.value;
        var_a = address(msg.sender);
        emit Event_dcbc1c05(0, address(msg.sender), msg.value, storage_map_d[var_a]);
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public {
        var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg0);
        var_a = address(msg.sender);
        require(!arg0 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
        var_a = address(msg.sender);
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
        bytes var_h = sha256(0x01000000000000000000000000 * (address(this)));
        require(var_h);
        require(!ret0.length < 0x20);
        var_i = uint256(var_k.length);
        storage_map_a[var_i] = (0x01 * 0x01) | (uint248(storage_map_a[var_i]));
        emit Event_3f7f2eda(address(arg0), arg1, address(arg2), arg3, arg4, arg5, address(msg.sender));
    }
    
    /// @custom:selector    0x19774d43
    /// @custom:signature   Unresolved_19774d43(address arg0, uint256 arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_19774d43(address arg0, uint256 arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = uint256(arg1);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x6c86888b
    /// @custom:signature   Unresolved_6c86888b(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9, uint256 arg10, address arg11) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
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
    /// @param              arg11 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_6c86888b(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9, uint256 arg10, address arg11) public returns (bool) {
        var_a = address(arg11);
        require(storage_map_d[var_a] < arg10);
        require(!storage_map_d[var_a] < arg10);
        return 0;
        return 0x01;
        bytes var_j = sha256(0x01000000000000000000000000 * (address(this)));
        require(var_j);
        require(!ret0.length < 0x20);
        var_a = uint256(var_k.length);
        require(bytes1(storage_map_d[var_a] / 0x01));
        require(!bytes1(storage_map_d[var_a] / 0x01));
        require(!block.number > arg4);
        var_a = uint256(var_k.length);
        require(!storage_map_d[var_a] > arg1);
        var_a = address(arg6);
        require(storage_map_d[var_a] == 0);
        require(storage_map_d[var_a]);
        require((storage_map_d[var_a] * arg1) / storage_map_d[var_a] == arg1);
        if (arg3) {
            require(arg3);
        }
        address var_q = ecrecover(uint256(keccak256(var_j)), bytes1(arg7), uint256(arg8), uint256(arg9));
        require(var_q);
        if (!(address(var_q)) == (address(arg6))) {
            require(!(address(var_q)) == (address(arg6)));
        }
    }
    
    /// @custom:selector    0x71ffcb16
    /// @custom:signature   Unresolved_71ffcb16(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_71ffcb16(address arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        unresolved_65e17c9d = (address(arg0) * 0x01) | (uint96(unresolved_65e17c9d));
    }
    
    /// @custom:selector    0xe8f6bc2e
    /// @custom:signature   Unresolved_e8f6bc2e(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e8f6bc2e(address arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        unresolved_f3412942 = (address(arg0) * 0x01) | (uint96(unresolved_f3412942));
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
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x0a19b14a
    /// @custom:signature   Unresolved_0a19b14a(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9, uint256 arg10) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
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
    function Unresolved_0a19b14a(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9, uint256 arg10) public {
        bytes var_h = sha256(0x01000000000000000000000000 * (address(this)));
        require(var_h);
        require(!ret0.length < 0x20);
        var_i = uint256(var_k.length);
        require(bytes1(storage_map_a[var_i] / 0x01));
        require(!bytes1(storage_map_a[var_i] / 0x01));
        require(block.number > arg4);
        var_i = uint256(var_k.length);
        require((storage_map_a[var_i] + arg10) < storage_map_a[var_i]);
        require(!(storage_map_a[var_i] + arg10) < storage_map_a[var_i]);
        require(!(storage_map_a[var_i] + arg10) > arg1);
        require(arg10 == 0);
        require(arg10);
        require(((arg10 * unresolved_57786394) / arg10) == unresolved_57786394);
        require(0x0de0b6b3a7640000);
        require(arg10 == 0);
        require(arg10);
        require(!block.number > arg4);
        address var_q = ecrecover(uint256(keccak256(var_h)), bytes1(arg7), uint256(arg8), uint256(arg9));
        require(var_q);
        if (!(address(var_q)) == (address(arg6))) {
            if (!(address(var_q)) == (address(arg6))) {
            }
        }
    }
    
    /// @custom:selector    0x8f283970
    /// @custom:signature   Unresolved_8f283970(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8f283970(address arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        unresolved_f851a440 = (address(arg0) * 0x01) | (uint96(unresolved_f851a440));
    }
    
    /// @custom:selector    0xbb5f4629
    /// @custom:signature   Unresolved_bb5f4629(address arg0, uint256 arg1) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_bb5f4629(address arg0, uint256 arg1) public view returns (bool) {
        address var_b = address(arg0);
        var_b = uint256(arg1);
        return !(!bytes1(storage_map_e[var_b] / 0x01));
    }
    
    /// @custom:selector    0xfb6e155f
    /// @custom:signature   Unresolved_fb6e155f(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg7 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg8 ["uint256", "bytes32", "int256"]
    /// @param              arg9 ["uint256", "bytes32", "int256"]
    function Unresolved_fb6e155f(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9) public returns (uint256) {
        uint256 var_c = arg1;
        bytes var_h = sha256(0x01000000000000000000000000 * (address(this)));
        require(var_h);
        require(!ret0.length < 0x20);
        var_i = uint256(var_k.length);
        require(bytes1(storage_map_a[var_i] / 0x01));
        require(!bytes1(storage_map_a[var_i] / 0x01));
        require(!block.number > arg4);
        var_i = uint256(var_k.length);
        require(!storage_map_a[var_i] > arg1);
        var_i = address(arg6);
        require(storage_map_a[var_i] == 0);
        require(storage_map_a[var_i]);
        require((storage_map_a[var_i] * arg1) / storage_map_a[var_i] == arg1);
        require(arg3);
        require(!(arg1 - storage_map_a[var_i]) < ((storage_map_a[var_i] * arg1) / arg3));
        return var_c - storage_map_a[var_i];
        return (storage_map_a[var_i] * arg1) / arg3;
        return 0;
        address var_q = ecrecover(uint256(keccak256(var_h)), bytes1(arg7), uint256(arg8), uint256(arg9));
        require(var_q);
        require(!(address(var_q)) == (address(arg6)));
        require(address(var_q) == (address(arg6)));
        return 0;
    }
    
    /// @custom:selector    0x8823a9c0
    /// @custom:signature   Unresolved_8823a9c0(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8823a9c0(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        require(arg0 > unresolved_c281309e);
        require(!arg0 > unresolved_c281309e);
        unresolved_c281309e = arg0;
    }
    
    /// @custom:selector    0x9e281a98
    /// @custom:signature   Unresolved_9e281a98(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_9e281a98(address arg0, uint256 arg1) public {
        require(!(address(arg0)) == 0);
        var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        address var_d = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_d); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
        var_a = address(msg.sender);
        emit Event_f341246a(address(arg0), address(msg.sender), arg1, storage_map_d[var_a]);
    }
    
    /// @custom:selector    0x5e1d7ae4
    /// @custom:signature   Unresolved_5e1d7ae4(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_5e1d7ae4(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        require(arg0 < unresolved_731c2f81);
        require(!arg0 < unresolved_731c2f81);
        unresolved_731c2f81 = arg0;
    }
    
    /// @custom:selector    0x54d03b5c
    /// @custom:signature   Unresolved_54d03b5c(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_54d03b5c(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        require(!arg0 > unresolved_57786394);
        unresolved_57786394 = arg0;
    }
    
    /// @custom:selector    0x46be96c3
    /// @custom:signature   Unresolved_46be96c3(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg7 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg8 ["uint256", "bytes32", "int256"]
    /// @param              arg9 ["uint256", "bytes32", "int256"]
    function Unresolved_46be96c3(address arg0, uint256 arg1, address arg2, uint256 arg3, uint256 arg4, uint256 arg5, address arg6, bool arg7, uint256 arg8, uint256 arg9) public returns (uint256) {
        bytes var_h = sha256(0x01000000000000000000000000 * (address(this)));
        require(var_h);
        require(!ret0.length < 0x20);
        var_i = uint256(var_k.length);
        return storage_map_a[var_i];
    }
}