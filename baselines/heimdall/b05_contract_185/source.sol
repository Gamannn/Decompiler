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
    bytes public constant unresolved_69774c2d = ;
    
    string public unresolved_06fdde03;
    address public unresolved_2d014833;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_8da5cb5b;
    bool public unresolved_313ce567;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_d5abeb01;
    string public unresolved_95d89b41;
    uint256 public unresolved_664e9704;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x8b7afe2e
    /// @custom:signature   Unresolved_8b7afe2e() public view returns (uint256)
    function Unresolved_8b7afe2e() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] < arg1);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(arg1 > 0);
    }
    
    /// @custom:selector    0x1af77842
    /// @custom:signature   Unresolved_1af77842(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1af77842(address arg0) public {
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        unresolved_2d014833 = (address(arg0) * 0x0100) | (uint96(unresolved_2d014833));
    }
    
    /// @custom:selector    0x43d726d6
    /// @custom:signature   Unresolved_43d726d6() public
    function Unresolved_43d726d6() public {
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        unresolved_2d014833 = (0 * 0x01) | (uint248(unresolved_2d014833));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(storage_map_b[var_a] < arg2);
        require(storage_map_b[var_a] < arg2);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_b[var_a] + arg2) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
        require(arg2 > 0);
    }
    
    /// @custom:selector    0x8fb4b573
    /// @custom:signature   Unresolved_8fb4b573(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_8fb4b573(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(address(msg.sender) == 0x3a31ac87092909af0e01b4d8fc6e03157e91f4bb);
        require(!(bytes1(unresolved_8da5cb5b / 0x01)) == 0);
        unresolved_2d014833 = (0x01 * 0x01) | (uint248(unresolved_2d014833));
        unresolved_d5abeb01 = arg0;
        unresolved_664e9704 = arg1;
        unresolved_8da5cb5b = (0x01 * 0x01) | (uint248(unresolved_8da5cb5b));
        unresolved_2d014833 = (0x01 * 0x01) | (uint248(unresolved_2d014833));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0xb145c013
    /// @custom:signature   Unresolved_b145c013() public view returns (address)
    function Unresolved_b145c013() public view returns (address) {
        address var_a = address(msg.sender);
        if (storage_map_b[var_a] == 0) {
            if (storage_map_b[var_a]) {
                if (storage_map_b[var_a] * (address(this).balance) / storage_map_b[var_a] == (address(this).balance)) {
                    if (unresolved_d5abeb01) {
                        return (storage_map_b[var_a] * (address(this).balance)) / unresolved_d5abeb01;
                        if (storage_map_b[var_a] == 0) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xb4427263
    /// @custom:signature   Unresolved_b4427263() public view
    function Unresolved_b4427263() public view {
        require(msg.value > 0);
        require((bytes1(unresolved_2d014833 / 0x01)) == 0x01);
        require(msg.value == 0);
        require(msg.value);
        require(((msg.value * unresolved_664e9704) / msg.value) == unresolved_664e9704);
        require(!(unresolved_18160ddd + (msg.value * unresolved_664e9704)) < unresolved_18160ddd);
        require(!(unresolved_18160ddd + (msg.value * unresolved_664e9704)) > unresolved_d5abeb01);
        require(!(unresolved_18160ddd + (msg.value * unresolved_664e9704)) < unresolved_18160ddd);
        require(!unresolved_d5abeb01 > (unresolved_18160ddd + (msg.value * unresolved_664e9704)));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] == 0);
        require(storage_map_b[var_a]);
        require(storage_map_b[var_a] * (address(this).balance) / storage_map_b[var_a] == (address(this).balance));
        require(unresolved_d5abeb01);
        var_a = address(msg.sender);
        require(!storage_map_b[var_a] > unresolved_18160ddd);
        unresolved_18160ddd = unresolved_18160ddd - storage_map_b[var_a];
        var_a = address(msg.sender);
        storage_map_b[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_a] * (address(this).balance) / unresolved_d5abeb01);
        if (storage_map_b[var_a] == 0) {
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
}