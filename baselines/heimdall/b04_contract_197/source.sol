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
    uint256 public unresolved_c42bb1e4;
    uint256 public unresolved_a5c860ba;
    address public unresolved_ca4b208b;
    bool public unresolved_8a7e30a1;
    address public unresolved_fc0c546a;
    uint256 public unresolved_88908546;
    address public unresolved_6ad1fe02;
    bool public unresolved_a089feea;
    uint256 public unresolved_4915ef4a;
    mapping(bytes32 => bytes32) storage_map_f;
    mapping(bytes32 => bytes32) storage_map_j;
    bytes32 store_d;
    
    
    /// @custom:selector    0x2a707d2c
    /// @custom:signature   Unresolved_2a707d2c(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_2a707d2c(uint256 arg0, uint256 arg1) public {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        require(keccak256(var_h) == store_d);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg1);
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xcc63a3c9
    /// @custom:signature   Unresolved_cc63a3c9(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_cc63a3c9(address arg0) public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        unresolved_fc0c546a = (uint96(unresolved_fc0c546a)) | (address(arg0));
        unresolved_8a7e30a1 = 0x0100 | (uint248(unresolved_8a7e30a1));
    }
    
    /// @custom:selector    0x3166f49f
    /// @custom:signature   Unresolved_3166f49f(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3166f49f(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xd4701c35
    /// @custom:signature   Unresolved_d4701c35(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d4701c35(uint256 arg0) public {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        require(keccak256(var_h) == store_d);
        unresolved_a089feea = 0x01 | (uint248(unresolved_a089feea));
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        unresolved_a089feea = 0x01 | (uint248(unresolved_a089feea));
    }
    
    /// @custom:selector    0x9cd3cb5d
    /// @custom:signature   Unresolved_9cd3cb5d(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9cd3cb5d(address arg0) public {
        address var_a = address(msg.sender);
        uint256 var_b = 0;
        require(storage_map_j[var_a]);
        require(!(address(unresolved_6ad1fe02)) == (address(msg.sender)));
        require(bytes1(unresolved_8a7e30a1));
        address var_e = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_70a08231(var_e, var_f); // call
        require(var_g.length);
        require(unresolved_c42bb1e4);
        var_a = address(msg.sender);
        unresolved_c42bb1e4 = unresolved_c42bb1e4 - storage_map_j[var_a];
        storage_map_j[var_a] = 0;
        var_e = address(unresolved_ca4b208b);
        address var_f = ((var_g.length * storage_map_j[var_a]) / unresolved_c42bb1e4) / 0x64;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }Unresolved_a9059cbb(var_e, var_f); // call
        require(var_g.length);
        var_e = address(msg.sender);
        var_f = ((var_g.length * storage_map_j[var_a]) / unresolved_c42bb1e4) - (((var_g.length * storage_map_j[var_a]) / unresolved_c42bb1e4) / 0x64);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }Unresolved_a9059cbb(var_e, var_f); // call
        require(var_g.length);
        var_a = address(msg.sender);
        storage_map_j[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_j[var_a]);
    }
    
    /// @custom:selector    0x50d7d290
    /// @custom:signature   Unresolved_50d7d290() public
    function Unresolved_50d7d290() public {
        require(unresolved_88908546);
        address var_a = address(msg.sender);
        require(storage_map_j[var_a]);
        require(unresolved_4915ef4a);
        var_a = address(msg.sender);
        unresolved_4915ef4a = unresolved_4915ef4a - storage_map_j[var_a];
        unresolved_88908546 = unresolved_88908546 - ((storage_map_j[var_a] * unresolved_88908546) / unresolved_4915ef4a);
        storage_map_j[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer((storage_map_j[var_a] * unresolved_88908546) / unresolved_4915ef4a);
    }
}