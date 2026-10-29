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
    address public unresolved_08daaf4a;
    uint256 public unresolved_803287de;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_d7be503f;
    bool public unresolved_313ce567;
    address public unresolved_084794f8;
    bytes32 store_k;
    mapping(bytes32 => bytes32) storage_map_n;
    string public unresolved_06fdde03;
    bool public unresolved_0df3a342;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_e79ffa11;
    uint256 public unresolved_79e2bbea;
    address public unresolved_b2bdfa7b;
    uint256 store_l;
    mapping(bytes32 => bytes32) storage_map_d;
    string public unresolved_95d89b41;
    uint256 public unresolved_a253c06e;
    
    event Event_ddf252ad();
    
    /// @custom:selector    0x85c15d9a
    /// @custom:signature   Unresolved_85c15d9a(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_85c15d9a(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0xbe45fd62
    /// @custom:signature   Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public {
        address var_d = address(msg.sender);
        require(!storage_map_d[var_d] < arg1);
        require(!(address(arg0)) == (address(this)));
        require(address(arg0).code.length == 0);
        var_d = address(msg.sender);
        require(!arg1 > storage_map_d[var_d]);
        var_d = address(msg.sender);
        storage_map_d[var_d] = storage_map_d[var_d] - arg1;
        var_d = address(arg0);
        require(!(storage_map_d[var_d] + arg1) < storage_map_d[var_d]);
        var_d = address(arg0);
        storage_map_d[var_d] = storage_map_d[var_d] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        var_d = address(arg0);
        require(bytes1(storage_map_d[var_d] / 0x01));
        address var_g = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_2aeacd4a(var_g); // call
        require(0x01);
        require(!bytes1(unresolved_0df3a342 / 0x01));
        require(!(unresolved_803287de + arg1) < unresolved_803287de);
        unresolved_803287de = unresolved_803287de + arg1;
        var_d = address(msg.sender);
        require(!arg1 > storage_map_d[var_d]);
    }
    
    /// @custom:selector    0xd34dd1f0
    /// @custom:signature   Unresolved_d34dd1f0(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d34dd1f0(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        require(arg1 == 0);
        require(arg1);
        require(((arg1 * 0x0de0b6b3a7640000) / arg1) == 0x0de0b6b3a7640000);
        require(!bytes1(unresolved_0df3a342 / 0x010000));
        require(!bytes1(unresolved_0df3a342 / 0x01000000));
        (bool success, bytes memory ret0) = address(unresolved_084794f8 / 0x01).transfer(store_k);
        store_k = 0;
        require(!(arg1 * 0x0de0b6b3a7640000) > (address(this).balance));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1 * 0x0de0b6b3a7640000);
        require(arg1 == 0);
    }
    
    /// @custom:selector    0x0da590d4
    /// @custom:signature   Unresolved_0da590d4() public
    function Unresolved_0da590d4() public {
        require(bytes1(unresolved_0df3a342 / 0x01000000));
        (bool success, bytes memory ret0) = address(unresolved_084794f8 / 0x01).transfer(store_k);
        store_k = 0;
    }
    
    /// @custom:selector    0x9ea55bb0
    /// @custom:signature   Unresolved_9ea55bb0(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_9ea55bb0(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        require(arg0 < 0);
        require(!arg0 < 0);
        store_l = arg0 * 0x64;
    }
    
    /// @custom:selector    0xe77b077f
    /// @custom:signature   Unresolved_e77b077f(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e77b077f(address arg0) public view returns (bool) {
        address var_a = address(arg0);
        return !(!bytes1(storage_map_n[var_a] / 0x01));
    }
    
    /// @custom:selector    0x4e2133ba
    /// @custom:signature   Unresolved_4e2133ba(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4e2133ba(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        require(address(arg0).code.length > 0);
        address var_a = address(arg0);
        storage_map_n[var_a] = arg1;
    }
    
    /// @custom:selector    0x2aeacd4a
    /// @custom:signature   Unresolved_2aeacd4a(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_2aeacd4a(address arg0, address arg1, uint256 arg2) public {
        address var_a = address(msg.sender);
        require(storage_map_n[var_a] > 0);
        var_a = address(arg0);
        require(arg2 == 0);
        require(arg2);
        require(((arg2 * storage_map_n[var_a]) / arg2) == storage_map_n[var_a]);
        require(!(arg2 * storage_map_n[var_a]) > unresolved_18160ddd);
        var_a = address(arg1);
        require(!(storage_map_n[var_a] + (arg2 * storage_map_n[var_a])) < storage_map_n[var_a]);
        var_a = address(arg1);
        storage_map_n[var_a] = storage_map_n[var_a] + (arg2 * storage_map_n[var_a]);
        require(!(arg2 * storage_map_n[var_a]) > unresolved_18160ddd);
    }
    
    /// @custom:selector    0xc1d6036b
    /// @custom:signature   Unresolved_c1d6036b(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c1d6036b(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_n[var_a];
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x88a8c95c
    /// @custom:signature   Unresolved_88a8c95c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_88a8c95c(address arg0) public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        unresolved_b2bdfa7b = (address(arg0) * 0x01) | (uint96(unresolved_b2bdfa7b));
    }
    
    /// @custom:selector    0xec2f5685
    /// @custom:signature   Unresolved_ec2f5685(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_ec2f5685(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_b[var_b] / 0x01));
    }
    
    /// @custom:selector    0xafbddfa9
    /// @custom:signature   Unresolved_afbddfa9() public
    function Unresolved_afbddfa9() public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        if (unresolved_0df3a342 / 0x01) {
            unresolved_0df3a342 = (0 * 0x01) | (uint248(unresolved_0df3a342));
            unresolved_0df3a342 = (0x01 * 0x01) | (uint248(unresolved_0df3a342));
        }
    }
    
    /// @custom:selector    0xc42edd61
    /// @custom:signature   Unresolved_c42edd61() public
    function Unresolved_c42edd61() public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        if (!unresolved_0df3a342 / 0x01000000) {
            unresolved_0df3a342 = (0 * 0x01000000) | (uint248(unresolved_0df3a342));
            unresolved_0df3a342 = (0x01 * 0x01000000) | (uint248(unresolved_0df3a342));
        }
    }
    
    /// @custom:selector    0x53e1509c
    /// @custom:signature   Unresolved_53e1509c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_53e1509c(address arg0) public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        address var_a = address(arg0);
        storage_map_n[var_a] = (0x01 * 0x01) | (uint248(storage_map_n[var_a]));
    }
    
    /// @custom:selector    0xf4ed216c
    /// @custom:signature   Unresolved_f4ed216c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f4ed216c(address arg0) public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        address var_a = address(arg0);
        storage_map_n[var_a] = (0 * 0x01) | (uint248(storage_map_n[var_a]));
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        unresolved_e79ffa11 = (address(arg0) * 0x01) | (uint96(unresolved_e79ffa11));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(!storage_map_n[var_a] < arg1);
        require(!(address(arg0)) == (address(this)));
        require(address(arg0).code.length == 0);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_n[var_a]);
        var_a = address(msg.sender);
        storage_map_n[var_a] = storage_map_n[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_n[var_a] + arg1) < storage_map_n[var_a]);
        var_a = address(arg0);
        storage_map_n[var_a] = storage_map_n[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        var_a = address(arg0);
        require(bytes1(storage_map_n[var_a] / 0x01));
        address var_d = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_2aeacd4a(var_d); // call
        require(0x01);
        require(!bytes1(unresolved_0df3a342 / 0x01));
        require(!(unresolved_803287de + arg1) < unresolved_803287de);
        unresolved_803287de = unresolved_803287de + arg1;
        var_a = address(msg.sender);
        require(!arg1 > storage_map_n[var_a]);
    }
    
    /// @custom:selector    0x626ebe39
    /// @custom:signature   Unresolved_626ebe39() public
    function Unresolved_626ebe39() public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        if (unresolved_0df3a342 / 0x0100) {
            unresolved_0df3a342 = (0 * 0x0100) | (uint248(unresolved_0df3a342));
            unresolved_0df3a342 = (0x01 * 0x0100) | (uint248(unresolved_0df3a342));
        }
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   Unresolved_12065fe0() public view returns (uint256)
    function Unresolved_12065fe0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_n[var_a];
    }
    
    /// @custom:selector    0xda9c87fa
    /// @custom:signature   Unresolved_da9c87fa(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_da9c87fa(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        require(!(address(msg.sender)) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        unresolved_d7be503f = arg0;
    }
    
    /// @custom:selector    0x6230ebda
    /// @custom:signature   Unresolved_6230ebda() public
    function Unresolved_6230ebda() public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b2bdfa7b / 0x01)));
        require(!(unresolved_18160ddd + unresolved_803287de) < unresolved_18160ddd);
        unresolved_18160ddd = unresolved_18160ddd + unresolved_803287de;
        unresolved_803287de = 0;
    }
    
    /// @custom:selector    0x0a9a70c0
    /// @custom:signature   Unresolved_0a9a70c0(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0a9a70c0(address arg0) public {
        require(address(msg.sender) == (address(unresolved_e79ffa11 / 0x01)));
        unresolved_084794f8 = (address(arg0) * 0x01) | (uint96(unresolved_084794f8));
    }
}