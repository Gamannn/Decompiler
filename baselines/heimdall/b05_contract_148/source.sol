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
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_f31174ee;
    
    event Event_63bc1b84();
    event Event_dcbc1c05();
    event Event_8be0079c();
    
    /// @custom:selector    0x338b5dea
    /// @custom:signature   Unresolved_338b5dea(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_338b5dea(address arg0, uint256 arg1) public {
        var_a = address(msg.sender);
        require(!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        var_a = address(msg.sender);
        storage_map_a[var_a] = block.number;
        address var_d = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_d); // call
        require(!ret0.length < 0x20);
        require(var_g.length);
        var_a = address(msg.sender);
        emit Event_dcbc1c05(address(arg0), address(msg.sender), arg1, storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x4b023cf8
    /// @custom:signature   Unresolved_4b023cf8(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4b023cf8(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_65e17c9d = (address(arg0) * 0x01) | (uint96(unresolved_65e17c9d));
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
        var_a = address(msg.sender);
        require((bytes1(storage_map_a[var_a] / 0x01)) == 0x01);
    }
    
    /// @custom:selector    0x3823d66c
    /// @custom:signature   Unresolved_3823d66c(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3823d66c(uint256 arg0) public view returns (bool) {
        uint256 var_b = uint256(arg0);
        return !(!bytes1(storage_map_e[var_b] / 0x01));
    }
    
    /// @custom:selector    0xbc6df0e6
    /// @custom:signature   Unresolved_bc6df0e6(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_bc6df0e6(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.number);
        require(!(block.number - storage_map_a[var_a]) < unresolved_f31174ee);
        var_a = address(msg.sender);
        storage_map_a[var_a] = (arg0 * 0x01) | (uint248(storage_map_a[var_a]));
        var_a = address(msg.sender);
        storage_map_a[var_a] = block.number;
        emit Event_63bc1b84(address(msg.sender), arg0);
    }
    
    /// @custom:selector    0xf7213db6
    /// @custom:signature   Unresolved_f7213db6(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f7213db6(uint256 arg0) public view returns (uint256) {
        uint256 var_b = uint256(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x2a77709d
    /// @custom:signature   Unresolved_2a77709d(bool arg0) public
    /// @param              arg7 ["bool", "uint8", "bytes1", "int8"]
    function Unresolved_2a77709d(bool arg0) public {
        var_b = msg.data[260:324];
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_c = address(msg.sender);
        require(bytes1(storage_map_f[var_c] / 0x01));
        require(0x02 < 0x04);
        require(block.number < (var_e));
        require(0 < 0x04);
        require(0x01 < 0x04);
        require(0x02 < 0x04);
        require(0x03 < 0x04);
        require(0 < 0x03);
        require(0x01 < 0x03);
        require(0x02 < 0x03);
        require(0 < 0x02);
        require(0x01 < 0x02);
        address var_u = ecrecover(uint256(keccak256(var_b)), bytes1(arg7), uint256(var_h), uint256(var_j));
        require(var_u);
        require(address(var_u) == (address(var_e)));
        require(0 < 0x04);
        require(0 < 0x03);
        require(0x02 < 0x03);
        var_c = address(var_e);
        require(!storage_map_f[var_c] < (var_h));
        require(0 < 0x04);
        require(0x03 < 0x04);
        require(!(var_m) > (var_h));
        require(0 < 0x04);
        require(0 < 0x04);
        var_c = uint256(keccak256(var_b));
        require(!(storage_map_f[var_c] + (var_h)) < storage_map_f[var_c]);
        require(!(storage_map_f[var_c] + (var_h)) > (var_h));
        require(0 < 0x04);
        require(0 < 0x03);
        require(0x02 < 0x03);
        var_c = address(var_e);
        require(!(var_h) > storage_map_f[var_c]);
        require(0 < 0x03);
        require(0x02 < 0x03);
        var_c = address(var_e);
        storage_map_f[var_c] = storage_map_f[var_c] - (var_h);
        require(0 < 0x04);
        require(0 < 0x03);
        require(0x01 < 0x03);
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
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
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(!arg7 > arg1);
        require(!(address(arg0)) == 0);
        require(!(arg7 + arg1) < arg7);
        var_a = address(arg2);
        require(!storage_map_a[var_a] < (arg7 + arg1));
        var_a = uint256(keccak256(var_i));
        require(!bytes1(storage_map_a[var_a] / 0x01));
        var_a = uint256(keccak256(var_i));
        storage_map_a[var_a] = (0x01 * 0x01) | (uint248(storage_map_a[var_a]));
        address var_p = ecrecover(uint256(keccak256(var_i)), bytes1(arg4), uint256(arg5), uint256(arg6));
        require(var_p);
        require(address(var_p) == (address(arg2)));
        require(!(address(arg0)) == 0);
        require(!(arg7 + arg1) < arg7);
        var_a = address(arg2);
        require(!(arg7 + arg1) > storage_map_a[var_a]);
        require(!(arg7 + arg1) < arg7);
        var_a = address(arg2);
        require(!(arg7 + arg1) > storage_map_a[var_a]);
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
    }
    
    /// @custom:selector    0x0733ac4d
    /// @custom:signature   Unresolved_0733ac4d(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0733ac4d(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_e[var_b] / 0x01));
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
    
    /// @custom:selector    0x8192433f
    /// @custom:signature   Unresolved_8192433f(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_8192433f(address arg0, address arg1, uint256 arg2) public {
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = block.number;
        address var_d = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_d); // call
        require(!ret0.length < 0x20);
        require(var_g.length);
        var_a = address(arg1);
        emit Event_dcbc1c05(address(arg0), address(arg1), arg2, storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xf7888aec
    /// @custom:signature   Unresolved_f7888aec(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f7888aec(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x4b0bddd2
    /// @custom:signature   Unresolved_4b0bddd2(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4b0bddd2(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_a[var_a] = (arg1 * 0x01) | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xdd93c74a
    /// @custom:signature   Unresolved_dd93c74a(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_dd93c74a(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(!arg0 > 0x0186a0);
        require(!arg0 < 0x1770);
        unresolved_f31174ee = arg0;
        return 0x01;
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   Unresolved_429b62e5(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_429b62e5(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_e[var_b] / 0x01));
    }
    
    /// @custom:selector    0x254dcfe2
    /// @custom:signature   Unresolved_254dcfe2(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_254dcfe2(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0xd0e30db0
    /// @custom:signature   Unresolved_d0e30db0() public payable
    function Unresolved_d0e30db0() public payable {
        var_a = address(msg.sender);
        require(!(storage_map_a[var_a] + msg.value) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] + msg.value;
        var_a = address(msg.sender);
        storage_map_a[var_a] = block.number;
        var_a = address(msg.sender);
        emit Event_dcbc1c05(0, address(msg.sender), msg.value, storage_map_a[var_a]);
    }
}