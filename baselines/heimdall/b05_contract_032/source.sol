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
    uint256 public unresolved_a6f2ae3a;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_h;
    string public unresolved_06fdde03;
    bool public unresolved_5dd4599a;
    address public unresolved_8da5cb5b;
    bool public unresolved_313ce567;
    uint256 public unresolved_18160ddd;
    string public unresolved_95d89b41;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public unresolved_4b750334;
    uint256 store_d;
    
    event Event_cc16f5db();
    event Event_7084f547();
    event Event_c1c90b8e();
    event Event_d598d2ab();
    event Event_ddf252ad();
    event Event_713eb400();
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        var_d = address(arg0);
        storage_map_c[var_d] = arg1;
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_00000000(var_g); // call
        return 0x01;
    }
    
    /// @custom:selector    0xf3fef3a3
    /// @custom:signature   Unresolved_f3fef3a3(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_f3fef3a3(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_7084f547(address(arg0), arg1);
    }
    
    /// @custom:selector    0x8d60e30b
    /// @custom:signature   Unresolved_8d60e30b(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_8d60e30b(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg3)) / 0x20) * 0x20));
        require(!(address(arg0)) == 0);
        address var_d = address(msg.sender);
        require(!bytes1(storage_map_c[var_d] / 0x01));
        require(!(address(msg.sender).balance) < store_d);
        var_d = address(msg.sender);
        require(!bytes1(storage_map_c[var_d] / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        var_d = address(msg.sender);
        require(!storage_map_c[var_d] < ((store_d - (address(msg.sender).balance)) * unresolved_4b750334));
        var_d = address(this);
        storage_map_c[var_d] = storage_map_c[var_d] + ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] - ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334);
        emit Event_ddf252ad(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        require(arg2);
        var_d = address(msg.sender);
        require(!storage_map_c[var_d] < arg1);
        var_d = address(arg0);
        require((storage_map_c[var_d] + arg1) > storage_map_c[var_d]);
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] - arg1;
        var_d = address(arg0);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        var_d = address(msg.sender);
        require(!(uint32(storage_map_c[var_d] / 0x01)) == 0);
        var_d = address(msg.sender);
        storage_map_c[var_d] = (uint32((storage_map_c[var_d] / 0x01) + 0x01) * 0x01) | (uint224(storage_map_c[var_d]));
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        require(!bytes1(var_a.length));
        emit Event_d598d2ab(address(msg.sender), address(arg0), arg1, (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + var_a))))) - var_a, block.timestamp, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_m));
        emit Event_d598d2ab(address(msg.sender), address(arg0), arg1, (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + var_a))))) - var_a, block.timestamp, var_a.length);
        require(!(address(arg0)) == 0);
        var_d = address(msg.sender);
        require(!bytes1(storage_map_c[var_d] / 0x01));
        var_d = address(msg.sender);
        require(!storage_map_c[var_d] < arg1);
        var_d = address(arg0);
        require((storage_map_c[var_d] + arg1) > storage_map_c[var_d]);
        require(unresolved_4b750334);
        require(store_d > (((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!arg2 > storage_map_g[var_a]);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        require(!(address(arg1)) == 0);
        var_a = address(arg0);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        require(!storage_map_g[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_g[var_a] + arg2) > storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        var_a = address(arg1);
        storage_map_g[var_a] = storage_map_g[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   Unresolved_e4849b32(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4849b32(uint256 arg0) public returns (uint256) {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg0);
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + arg0;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg0;
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 / unresolved_4b750334);
        emit Event_ddf252ad(address(msg.sender), address(this), arg0);
        return arg0 / unresolved_4b750334;
        require(unresolved_4b750334);
        require(store_d > (arg0 / unresolved_4b750334));
    }
    
    /// @custom:selector    0xf58d3321
    /// @custom:signature   Unresolved_f58d3321(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f58d3321(uint256 arg0) public {
        unresolved_5dd4599a = (arg0 * 0x0100) | (uint248(unresolved_5dd4599a));
    }
    
    /// @custom:selector    0xaab60ebc
    /// @custom:signature   Unresolved_aab60ebc(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_aab60ebc(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xbf120ae5
    /// @custom:signature   Unresolved_bf120ae5(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_bf120ae5(address arg0, uint256 arg1) public {
        require(arg1);
        require(!arg1);
        address var_a = address(msg.sender);
        require(bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Event_713eb400(address(arg0), arg1);
        var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Event_713eb400(address(arg0), arg1);
        if (arg1) {
            if (arg1) {
                var_a = address(arg0);
                storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
                emit Event_713eb400(address(arg0), arg1);
            }
        }
    }
    
    /// @custom:selector    0x1631eb07
    /// @custom:signature   Unresolved_1631eb07(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_1631eb07(address arg0, uint256 arg1) public {
        address var_a = address(arg0);
        require(storage_map_g[var_a] > arg1);
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        require(!arg1 == 0);
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < ((store_d - (address(msg.sender).balance)) * unresolved_4b750334));
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334);
        emit Event_ddf252ad(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Event_c1c90b8e(address(arg0), address(msg.sender), arg1);
        require(unresolved_4b750334);
        require(store_d > (((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334));
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Event_c1c90b8e(address(arg0), address(msg.sender), arg1);
        var_a = address(msg.sender);
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - storage_map_g[var_a];
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - storage_map_g[var_a];
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + storage_map_g[var_a];
        emit Event_c1c90b8e(address(arg0), address(msg.sender), storage_map_g[var_a]);
    }
    
    /// @custom:selector    0x15490ebb
    /// @custom:signature   Unresolved_15490ebb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_15490ebb(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < ((store_d - (address(msg.sender).balance)) * unresolved_4b750334));
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334);
        emit Event_ddf252ad(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        require(unresolved_4b750334);
        require(store_d > (((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334));
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   Unresolved_429b62e5(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_429b62e5(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0x4b0bddd2
    /// @custom:signature   Unresolved_4b0bddd2(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4b0bddd2(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
    }
    
    /// @custom:selector    0xc91d956c
    /// @custom:signature   Unresolved_c91d956c(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c91d956c(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        store_d = arg0;
    }
    
    /// @custom:selector    0xed9beb05
    /// @custom:signature   Unresolved_ed9beb05(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ed9beb05(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_5dd4599a = (arg0 * 0x010000) | (uint248(unresolved_5dd4599a));
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_g[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xb2aa9f0f
    /// @custom:signature   Unresolved_b2aa9f0f(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b2aa9f0f(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        unresolved_18160ddd = unresolved_18160ddd + arg1;
        emit Event_ddf252ad(0, address(unresolved_8da5cb5b / 0x01), arg1);
        emit Event_ddf252ad(address(unresolved_8da5cb5b / 0x01), address(arg0), arg1);
    }
    
    /// @custom:selector    0x559f05dc
    /// @custom:signature   Unresolved_559f05dc(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_559f05dc(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x15c32297
    /// @custom:signature   Unresolved_15c32297(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_15c32297(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
    }
    
    /// @custom:selector    0x40a57cb8
    /// @custom:signature   Unresolved_40a57cb8(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_40a57cb8(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
    }
    
    /// @custom:selector    0x63a846f8
    /// @custom:signature   Unresolved_63a846f8(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_63a846f8(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg0;
        unresolved_18160ddd = unresolved_18160ddd - arg0;
        emit Event_cc16f5db(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x8d995f94
    /// @custom:signature   Unresolved_8d995f94(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_8d995f94(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require((bytes1(storage_map_g[var_a] / 0x01)) == 0x01);
        require(!(address(arg0)) == 0);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_g[var_a] + arg1) > storage_map_g[var_a]);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        require(0x01);
        require(0x01);
        require(bytes1(unresolved_5dd4599a / 0x0100));
        var_a = address(arg0);
        storage_map_g[var_a] = (0x01 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Event_713eb400(address(arg0), 0x01);
        var_a = address(msg.sender);
        require(bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        storage_map_g[var_a] = (0x01 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Event_713eb400(address(arg0), 0x01);
        require(0x01);
        var_a = address(arg0);
        storage_map_g[var_a] = (0x01 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Event_713eb400(address(arg0), 0x01);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        require(bytes1(unresolved_5dd4599a / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < ((store_d - (address(msg.sender).balance)) * unresolved_4b750334));
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - ((store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334);
        emit Event_ddf252ad(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * unresolved_4b750334);
        require(!(address(arg0)) == 0);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_g[var_a] + arg1) > storage_map_g[var_a]);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        require(unresolved_4b750334);
        require(store_d > (((store_d - (address(msg.sender).balance)) * unresolved_4b750334) / unresolved_4b750334));
        require(!bytes1(unresolved_5dd4599a / 0x010000));
    }
    
    /// @custom:selector    0xd0516650
    /// @custom:signature   Unresolved_d0516650(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d0516650(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0xd75b363f
    /// @custom:signature   Unresolved_d75b363f(address arg0, address arg1) public view returns (uint32)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d75b363f(address arg0, address arg1) public view returns (uint32) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return uint32(storage_map_h[var_b] / 0x01);
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        unresolved_18160ddd = unresolved_18160ddd - arg1;
        emit Event_cc16f5db(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xa5fb929a
    /// @custom:signature   Unresolved_a5fb929a(address arg0) public view returns (uint32)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a5fb929a(address arg0) public view returns (uint32) {
        address var_b = address(arg0);
        return uint32(storage_map_h[var_b] / 0x01);
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   Unresolved_05fefda7(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_05fefda7(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_4b750334 = arg0;
        unresolved_a6f2ae3a = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xd15ee9ff
    /// @custom:signature   Unresolved_d15ee9ff(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d15ee9ff(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_5dd4599a = (arg0 * 0x01) | (uint248(unresolved_5dd4599a));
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
    
    /// @custom:selector    0x6f58659b
    /// @custom:signature   Unresolved_6f58659b(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_6f58659b(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xb5a1a64b
    /// @custom:signature   Unresolved_b5a1a64b(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b5a1a64b(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xcc5cab33
    /// @custom:signature   Unresolved_cc5cab33(address arg0, uint32 arg1) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint32", "bytes4", "int32"]
    function Unresolved_cc5cab33(address arg0, uint32 arg1) public view returns (address) {
        address var_b = address(arg0);
        var_b = uint32(arg1);
        return address(storage_map_h[var_b] / 0x01);
    }
}