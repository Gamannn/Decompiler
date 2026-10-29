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
    string public constant unresolved_06fdde03 = "preICO for HumansOnly.Network on ETH";
    uint256 public constant unresolved_bf5c844b = 36028;
    uint256 public constant unresolved_d4b2931c = 800000000000000000000000;
    uint256 public constant unresolved_cf8d652c = 1000;
    bytes public constant unresolved_131be36c = 0xBytes([82, 101, 103, 117, 108, 97, 116, 105, 111, 110, 115, 32, 111, 102, 32, 73, 67, 79, 32, 97, 110, 100, 32, 112, 114, 101, 73, 67, 79, 32, 97, 110, 100, 32, 117, 115, 97, 103, 101, 32, 111, 102, 32, 116, 104, 105, 115, 32, 115, 109, 97, 114, 116, 99, 111, 110, 116, 114, 97, 99, 116, 32, 97, 114, 101, 32, 112, 114, 101, 115, 101, 110, 116, 32, 97, 116, 32, 119, 101, 98, 115, 105, 116, 101, 32, 32, 104, 117, 109, 97, 110, 115, 79, 110, 108, 121, 46, 110, 101, 116, 119, 111, 114, 107, 32, 97, 110, 100, 32, 98, 121, 32, 117, 115, 105, 110, 103, 32, 116, 104, 105, 115, 32, 115, 109, 97, 114, 116, 99, 111, 110, 116, 114, 97, 99, 116, 32, 121, 111, 117, 32, 99, 111, 109, 109, 105, 116, 32, 116, 104, 97, 116, 32, 121, 111, 117, 32, 97, 99, 99, 101, 112, 116, 32, 97, 110, 100, 32, 119, 105, 108, 108, 32, 102, 111, 108, 108, 111, 119, 32, 116, 104, 111, 115, 101, 32, 114, 117, 108, 101, 115]);
    uint256 public constant unresolved_37d35507 = 1000000000000000000000;
    uint256 public constant unresolved_41434351 = 5138;
    uint256 public constant unresolved_483d8b77 = 218;
    uint256 public constant unresolved_8026efaa = 23800000000000000000000000;
    uint256 public constant unresolved_313ce567 = 18;
    uint256 public constant unresolved_a55c974f = 5800000000000000000000000;
    string public constant unresolved_95d89b41 = "HON";
    uint256 public constant unresolved_6f7920fd = 283000000000000000000000000;
    
    bytes32 store_j;
    bool public unresolved_cb4c86b7;
    uint256 public unresolved_95a0f5eb;
    uint256 public unresolved_d648a647;
    address public unresolved_c005dc7b;
    address public unresolved_676d2e62;
    uint256 public unresolved_91b43d13;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public unresolved_4c53adb0;
    uint256 public unresolved_18160ddd;
    
    event Event_ddf252ad();
    event Event_bb28353e();
    
    /// @custom:selector    0xcaecc5aa
    /// @custom:signature   Unresolved_caecc5aa() public
    function Unresolved_caecc5aa() public {
        require(address(msg.sender) == (address(unresolved_cb4c86b7 / 0x01000000)));
        unresolved_cb4c86b7 = ((!bytes1(unresolved_cb4c86b7 / 0x0100)) * 0x0100) | (uint248(unresolved_cb4c86b7));
    }
    
    /// @custom:selector    0x6f766f20
    /// @custom:signature   Unresolved_6f766f20() public
    function Unresolved_6f766f20() public {
        require(bytes1(unresolved_cb4c86b7 / 0x0100));
        var_a = address(msg.sender);
        require(!storage_map_c[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        unresolved_18160ddd = unresolved_18160ddd - storage_map_c[var_a];
        require(0x03e8);
        emit Event_bb28353e(address(msg.sender), storage_map_c[var_a] / 0x03e8);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a] / 0x03e8);
    }
    
    /// @custom:selector    0x454b0608
    /// @custom:signature   Unresolved_454b0608(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_454b0608(uint256 arg0) public {
        require(!bytes1(unresolved_cb4c86b7 / 0x010000));
        require(!arg0 == 0);
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        unresolved_18160ddd = unresolved_18160ddd - arg0;
        unresolved_95a0f5eb = unresolved_95a0f5eb + arg0;
    }
    
    /// @custom:selector    0xf559417c
    /// @custom:signature   Unresolved_f559417c() public
    function Unresolved_f559417c() public {
        require(block.number > (unresolved_91b43d13 + 0x2824));
        unresolved_cb4c86b7 = (0 * 0x01) | (uint248(unresolved_cb4c86b7));
        (bool success, bytes memory ret0) = address(unresolved_c005dc7b / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x8e49a2c2
    /// @custom:signature   Unresolved_8e49a2c2() public
    function Unresolved_8e49a2c2() public {
        require(address(msg.sender) == (address(unresolved_676d2e62 / 0x01)));
        unresolved_cb4c86b7 = ((!bytes1(unresolved_cb4c86b7 / 0x010000)) * 0x010000) | (uint248(unresolved_cb4c86b7));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_676d2e62 / 0x01)));
        require(!block.number < (unresolved_91b43d13 + 0x011978));
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] < arg1);
        require(storage_map_c[var_a] < arg1);
        return 0;
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(!arg1 > 0);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        return 0;
        require(address(msg.sender) == (address(unresolved_676d2e62 / 0x01)));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xeab5cd84
    /// @custom:signature   Unresolved_eab5cd84(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_eab5cd84(address arg0) public payable {
        require(bytes1(unresolved_cb4c86b7 / 0x01));
        require(!block.number < unresolved_d648a647);
        require(!block.number > unresolved_91b43d13);
        require(!msg.value == 0);
        require(0x03e8);
        require(!msg.value > ((0xea1794bd9c8ab0fb000000 - unresolved_18160ddd) / 0x03e8));
        store_j = 0x03e8;
        require(!unresolved_18160ddd < 0xa968163f0a57b4000000);
        require(!unresolved_18160ddd > 0x04cc32a1490afbd9000000);
        store_j = 0x02ee;
        require(!unresolved_18160ddd > 0x13afd895d373b12b000000);
        store_j = 0x02ee;
        require(!block.number < unresolved_4c53adb0);
        store_j = store_j * 0x03;
        unresolved_18160ddd = unresolved_18160ddd + (msg.value * store_j);
        address var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + (msg.value * store_j);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + (msg.value * 0x03e8);
        emit Event_ddf252ad(0, address(arg0), msg.value * store_j);
        require(0x64);
        unresolved_18160ddd = unresolved_18160ddd + (((msg.value * store_j) * 0x12) / 0x64);
        var_a = address(unresolved_676d2e62 / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + (((msg.value * store_j) * 0x12) / 0x64);
        emit Event_ddf252ad(0, address(unresolved_676d2e62 / 0x01), ((msg.value * store_j) * 0x12) / 0x64);
    }
    
    /// @custom:selector    0xbe154a18
    /// @custom:signature   Unresolved_be154a18() public
    function Unresolved_be154a18() public {
        (bool success, bytes memory ret0) = address(unresolved_cb4c86b7 / 0x01000000).transfer(address(this).balance - 0x016345785d8a0000);
    }
    
    /// @custom:selector    0x4bb278f3
    /// @custom:signature   Unresolved_4bb278f3() public
    function Unresolved_4bb278f3() public {
        require(!(address(msg.sender)) == (address(unresolved_676d2e62 / 0x01)));
        require(!(address(msg.sender)) == (address(unresolved_676d2e62 / 0x01)));
        require(address(msg.sender) == (address(unresolved_676d2e62 / 0x01)));
        unresolved_cb4c86b7 = (0 * 0x01) | (uint248(unresolved_cb4c86b7));
        (bool success, bytes memory ret0) = address(unresolved_cb4c86b7 / 0x01000000).transfer(address(this).balance);
        unresolved_18160ddd = unresolved_18160ddd + (0xea1794bd9c8ab0fb000000 - unresolved_18160ddd);
        address var_a = address(unresolved_676d2e62 / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + (0xea1794bd9c8ab0fb000000 - unresolved_18160ddd);
        emit Event_ddf252ad(0, address(unresolved_676d2e62 / 0x01), 0xea1794bd9c8ab0fb000000 - unresolved_18160ddd);
    }
    
    /// @custom:selector    0x3667551c
    /// @custom:signature   Unresolved_3667551c() public
    function Unresolved_3667551c() public {
        require(address(msg.sender) == (address(unresolved_cb4c86b7 / 0x01000000)));
        (bool success, bytes memory ret0) = address(unresolved_cb4c86b7 / 0x01000000).transfer(address(this).balance - 0x0de0b6b3a7640000);
    }
}