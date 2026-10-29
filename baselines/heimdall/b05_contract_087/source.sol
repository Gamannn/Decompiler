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
    address public unresolved_370099d4;
    address public unresolved_8da5cb5b;
    address public unresolved_aeb89f14;
    address public unresolved_3fc8cef3;
    
    event Event_8be0079c();
    
    /// @custom:selector    0x4102bf5c
    /// @custom:signature   Unresolved_4102bf5c(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3, uint256 arg4) public pure returns (uint256)
    /// @param              arg9 ["uint256", "bytes32", "int256"]
    /// @param              arg14 ["uint256", "bytes32", "int256"]
    /// @param              arg15 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg16 ["uint256", "bytes32", "int256"]
    /// @param              arg17 ["uint256", "bytes32", "int256"]
    function Unresolved_4102bf5c(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3, uint256 arg4) public pure returns (uint256) {
        if (0x01 < 0x06) {
            return arg9;
        }
    }
    
    /// @custom:selector    0xc6dd5db5
    /// @custom:signature   Unresolved_c6dd5db5(address arg0, uint256 arg1, address arg2, address arg3, uint256 arg4, address arg5, uint256 arg6, uint256 arg7) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg6 ["uint256", "bytes32", "int256"]
    /// @param              arg7 ["uint256", "bytes32", "int256"]
    function Unresolved_c6dd5db5(address arg0, uint256 arg1, address arg2, address arg3, uint256 arg4, address arg5, uint256 arg6, uint256 arg7) public returns (bool) {
        uint256 var_i = uint256(keccak256(var_j));
        require(address(unresolved_370099d4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_370099d4 / 0x01).{ value: 0 ether }Unresolved_20158c44(var_i); // call
        return var_k.length;
    }
    
    /// @custom:selector    0x9e281a98
    /// @custom:signature   Unresolved_9e281a98(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_9e281a98(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(unresolved_8da5cb5b / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        return var_d.length;
    }
    
    /// @custom:selector    0xbdd5be2f
    /// @custom:signature   Unresolved_bdd5be2f(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3, uint256 arg4) public payable returns (uint256)
    /// @param              arg14 ["uint256", "bytes32", "int256"]
    /// @param              arg15 ["uint256", "bytes32", "int256"]
    /// @param              arg16 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg17 ["uint256", "bytes32", "int256"]
    /// @param              arg18 ["uint256", "bytes32", "int256"]
    function Unresolved_bdd5be2f(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3, uint256 arg4) public payable returns (uint256) {
        require(address(msg.sender) == (address(unresolved_aeb89f14 / 0x01)));
        var_a = var_a + 0xc0;
        var_b = msg.data[260:452];
        require(0 < 0x08);
        require(0 < 0x06);
        require(0x01 < 0x08);
        require(0x01 < 0x06);
        require(0x03 < 0x08);
        require(0x02 < 0x06);
        require(0x03 < 0x06);
        address var_d = address(var_e);
        require(address(unresolved_370099d4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_370099d4 / 0x01).{ value: msg.value }Unresolved_1d4d691d(var_d); // call
        require(0 < 0x08);
        require(0 < 0x06);
        require(0x01 < 0x08);
        require(0x01 < 0x06);
        require(0x03 < 0x08);
        require(0x02 < 0x06);
        require(0x03 < 0x06);
        var_d = uint256(keccak256(var_b));
        require(address(unresolved_370099d4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_370099d4 / 0x01).{ value: 0 ether }Unresolved_20158c44(var_d); // call
        require(var_a.length);
        require(0x01 < 0x08);
        require(0x02 < 0x08);
        require(0 < 0x06);
        var_d = address(var_n);
        require(address(var_h).code.length);
        (bool success, bytes memory ret0) = address(var_h).{ value: 0 ether }Unresolved_a9059cbb(var_d); // call
        require(var_a.length);
        if (0 < 0x06) {
            return var_e;
        }
    }
    
    /// @custom:selector    0x2183e390
    /// @custom:signature   Unresolved_2183e390(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2183e390(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_aeb89f14 = (address(arg0) * 0x01) | (uint96(unresolved_aeb89f14));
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
    
    /// @custom:selector    0x022fc88b
    /// @custom:signature   Unresolved_022fc88b(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_022fc88b(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(unresolved_370099d4 / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_095ea7b3(var_b); // call
        require(var_d.length);
    }
    
    /// @custom:selector    0xf14210a6
    /// @custom:signature   Unresolved_f14210a6(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f14210a6(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(arg0);
        return 0;
    }
    
    /// @custom:selector    0x4981b3ca
    /// @custom:signature   Unresolved_4981b3ca(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3, uint256 arg4) public returns (uint256)
    /// @param              arg14 ["uint256", "bytes32", "int256"]
    /// @param              arg15 ["uint256", "bytes32", "int256"]
    /// @param              arg16 ["bool", "uint8", "bytes1", "int8"]
    /// @param              arg17 ["uint256", "bytes32", "int256"]
    /// @param              arg18 ["uint256", "bytes32", "int256"]
    function Unresolved_4981b3ca(uint256 arg0, uint256 arg1, bool arg2, uint256 arg3, uint256 arg4) public returns (uint256) {
        require(address(msg.sender) == (address(unresolved_aeb89f14 / 0x01)));
        var_a = var_a + 0xc0;
        var_b = msg.data[260:452];
        require(address(msg.sender) == (address(unresolved_aeb89f14 / 0x01)));
        require(0x01 < 0x08);
        require(address(var_c) == (address(unresolved_3fc8cef3 / 0x01)));
        require(0x01 < 0x06);
        require(0x03 < 0x08);
        address var_e = address(this);
        require(address(var_g).code.length);
        (bool success, bytes memory ret0) = address(var_g).{ value: 0 ether }Unresolved_dd62ed3e(var_e); // call
        require(!var_a.length == 0);
        require(0x03 < 0x08);
        var_e = address(unresolved_370099d4 / 0x01);
        require(address(var_g).code.length);
        (bool success, bytes memory ret0) = address(var_g).{ value: 0 ether }Unresolved_095ea7b3(var_e); // call
        require(var_a.length);
        require(0 < 0x08);
        require(0 < 0x06);
        require(0x01 < 0x08);
        require(0x03 < 0x08);
        require(0x02 < 0x06);
        require(0x03 < 0x06);
        var_e = address(var_h);
        require(address(unresolved_370099d4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_370099d4 / 0x01).{ value: 0 ether }Unresolved_1d4d691d(var_e); // call
        require(0 < 0x08);
        require(0 < 0x06);
        require(0x01 < 0x08);
        require(0x03 < 0x08);
        require(0x02 < 0x06);
        require(0x03 < 0x06);
        var_e = uint256(keccak256(var_b));
        require(address(unresolved_370099d4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_370099d4 / 0x01).{ value: 0 ether }Unresolved_20158c44(var_e); // call
        require(var_a.length);
        require(0 < 0x06);
        var_e = var_h;
        require(address(unresolved_3fc8cef3 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_3fc8cef3 / 0x01).{ value: 0 ether }Unresolved_2e1a7d4d(var_e); // call
        require(0 < 0x06);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(var_h);
        if (0 < 0x06) {
            return var_h;
        }
    }
}