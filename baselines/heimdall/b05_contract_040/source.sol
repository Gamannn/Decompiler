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
    string public constant unresolved_06fdde03 = "Lucky ETH";
    string public constant unresolved_95d89b41 = "L";
    
    mapping(bytes32 => bytes32) storage_map_h;
    uint256 public unresolved_d87574e0;
    uint256 public unresolved_11a09ae7;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_8d5c4456;
    mapping(bytes32 => bytes32) storage_map_i;
    address public unresolved_cda368c3;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_9b1d834c;
    
    
    /// @custom:selector    0x19f092f4
    /// @custom:signature   Unresolved_19f092f4(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_19f092f4(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_b[var_b] / 0x01);
    }
    
    /// @custom:selector    0xb72a97e6
    /// @custom:signature   Unresolved_b72a97e6(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b72a97e6(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(!(address(unresolved_cda368c3 / 0x01)) == 0), "SafeMath sub failed");
        uint256 var_a = var_a + 0xe0;
        address var_i = address(unresolved_cda368c3 / 0x01);
        require(!(storage_map_h[var_i] == 0), "SafeMath sub failed");
        var_i = address(unresolved_cda368c3 / 0x01);
        storage_map_h[var_i] = 0;
        var_i = address(unresolved_cda368c3 / 0x01);
        storage_map_h[var_i] = uint96(storage_map_h[var_i]);
        var_i = address(unresolved_cda368c3 / 0x01);
        storage_map_h[var_i] = 0;
        require(!(0x01 > unresolved_8d5c4456), "SafeMath sub failed");
        require(!(unresolved_8d5c4456 == 0), "SafeMath sub failed");
        require(unresolved_8d5c4456, "SafeMath sub failed");
        require(!(!((unresolved_8d5c4456 * (unresolved_8d5c4456 - 0x01)) / unresolved_8d5c4456) == (unresolved_8d5c4456 - 0x01)), "SafeMath sub failed");
        require(0x02, "SafeMath sub failed");
        require(!(0x01 > unresolved_8d5c4456), "SafeMath sub failed");
        var_a = var_a + 0xe0;
        var_i = address(arg0);
        require(!(storage_map_h[var_i] == 0), "SafeMath add failed");
        require(!(!0 < 0x016345785d8a0000), "SafeMath add failed");
        unresolved_11a09ae7 = 0x01 + unresolved_11a09ae7;
        var_a = 0x14 + (0x20 + var_a);
        require(!(!var_a.length < 0x20), "SafeMath add failed");
        require(!(!(var_a.length - 0x20) < 0x20), "SafeMath add failed");
        require(block.timestamp, "SafeMath add failed");
        var_a = 0x14 + (0x20 + var_a);
        require(!(!var_a.length < 0x20), "SafeMath add failed");
        require(!(!(var_a.length - 0x20) < 0x20), "SafeMath add failed");
        require(block.timestamp, "SafeMath add failed");
        require(!((block.timestamp + block.prevrandao) < block.timestamp), "SafeMath add failed");
        require(0x05, "SafeMath mul failed");
        require(!(0 == 0), "SafeMath mul failed");
        require(0, "SafeMath mul failed");
        require(!(!0 == 0x1e), "SafeMath mul failed");
        require(0x64, "SafeMath mul failed");
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(msg.sender) == (address(tx.origin)));
        require(!(!address(msg.sender).code.length == 0), "SafeMath sub failed");
        uint256 var_a = var_a + 0xe0;
        address var_i = address(msg.sender);
        require(!(storage_map_h[var_i] == 0), "SafeMath sub failed");
        var_i = address(msg.sender);
        storage_map_h[var_i] = 0;
        var_i = address(msg.sender);
        storage_map_h[var_i] = uint96(storage_map_h[var_i]);
        var_i = address(msg.sender);
        storage_map_h[var_i] = 0;
        require(!(0x01 > unresolved_8d5c4456), "SafeMath sub failed");
        require(!(unresolved_8d5c4456 == 0), "SafeMath sub failed");
        require(unresolved_8d5c4456, "SafeMath sub failed");
        require(!(!((unresolved_8d5c4456 * (unresolved_8d5c4456 - 0x01)) / unresolved_8d5c4456) == (unresolved_8d5c4456 - 0x01)), "SafeMath sub failed");
        require(0x02, "SafeMath sub failed");
        require(!(0x01 > unresolved_8d5c4456), "SafeMath sub failed");
    }
    
    /// @custom:selector    0x10f01eba
    /// @custom:signature   Unresolved_10f01eba(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_10f01eba(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0xf088d547
    /// @custom:signature   Unresolved_f088d547(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f088d547(address arg0) public payable {
        require(address(msg.sender) == (address(tx.origin)));
        require(!(!address(msg.sender).code.length == 0), "no vitalik, no");
        require(!(msg.value < 0x3b9aca00), "no vitalik, no");
        require(!(msg.value > 0x152d02c7e14af6800000), "no vitalik, no");
        require(!(address(arg0) == 0), "SafeMath add failed");
        address var_f = address(msg.sender);
        storage_map_i[var_f] = (address(arg0) * 0x01) | (uint96(storage_map_i[var_f]));
        uint256 var_c = var_c + 0xe0;
        var_f = address(msg.sender);
        require(!(storage_map_i[var_f] == 0), "SafeMath add failed");
        require(!(!msg.value < 0x016345785d8a0000), "SafeMath add failed");
        unresolved_11a09ae7 = 0x01 + unresolved_11a09ae7;
        var_c = 0x14 + (0x20 + var_c);
        require(!(!var_c.length < 0x20), "SafeMath add failed");
        require(!(!(var_c.length - 0x20) < 0x20), "SafeMath add failed");
        require(block.timestamp, "SafeMath add failed");
        var_c = 0x14 + (0x20 + var_c);
        require(!(!var_c.length < 0x20), "SafeMath add failed");
        require(!(!(var_c.length - 0x20) < 0x20), "SafeMath add failed");
        require(block.timestamp, "SafeMath add failed");
        require(!((block.timestamp + block.prevrandao) < block.timestamp), "SafeMath add failed");
        require(0x05, "SafeMath mul failed");
        require(!(msg.value == 0), "SafeMath mul failed");
        require(msg.value, "SafeMath mul failed");
        require(!(!((msg.value * 0x1e) / msg.value) == 0x1e), "SafeMath mul failed");
        require(0x64, "SafeMath mul failed");
    }
}