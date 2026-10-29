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
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_e;
    bool public unresolved_8f32d59b;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public unresolved_978bbdb9;
    
    event Event_8be0079c();
    event Event_884edad9();
    event Event_6f8f7fd4();
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   Unresolved_715018a6() public
    function Unresolved_715018a6() public {
        require(msg.sender == (address(unresolved_8f32d59b)));
        emit Event_8be0079c(address(unresolved_8f32d59b), 0);
        unresolved_8f32d59b = uint96(unresolved_8f32d59b);
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        address var_a = msg.sender;
        require(storage_map_c[var_a] > 0);
        var_a = msg.sender;
        storage_map_c[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a]);
        emit Event_884edad9(msg.sender, storage_map_c[var_a]);
    }
    
    /// @custom:selector    0xb2d3c0e2
    /// @custom:signature   Unresolved_b2d3c0e2(address arg0, uint256 arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b2d3c0e2(address arg0, uint256 arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = arg1;
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x5177942a
    /// @custom:signature   Unresolved_5177942a(bool arg0) public
    /// @param              arg0 ["bool", "uint8", "bytes1", "int8"]
    function Unresolved_5177942a(bool arg0) public {
        require(msg.sender == (address(unresolved_8f32d59b)));
        require(bytes1(arg0) < (bytes1(unresolved_978bbdb9)), "Cannot raise fee rate");
        unresolved_978bbdb9 = (bytes1(arg0)) | (uint248(unresolved_978bbdb9));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8f32d59b)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8f32d59b), address(arg0));
        unresolved_8f32d59b = (address(arg0)) | (uint96(unresolved_8f32d59b));
    }
    
    /// @custom:selector    0x438b9ff2
    /// @custom:signature   Unresolved_438b9ff2(uint256 arg0, uint256 arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_438b9ff2(uint256 arg0, uint256 arg1) public payable {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg1  + 0x1f) / 0x20)));
        var_c = msg.data[36:36];
        address var_d = address(unresolved_8f32d59b);
        storage_map_e[var_d] = ((msg.value * (bytes1(unresolved_978bbdb9))) / 0x64) + storage_map_e[var_d];
        var_d = address(arg0);
        storage_map_e[var_d] = (msg.value - ((msg.value * (bytes1(unresolved_978bbdb9))) / 0x64)) + storage_map_e[var_d];
        if (var_a.length < 0x20) {
            if ((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20) {
                var_d = keccak256(var_j);
                storage_map_e[var_d] = storage_map_e[var_d] + msg.value;
                if (!var_a.length) {
                    emit Event_6f8f7fd4(msg.sender, address(arg0), 0x80, msg.value, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_o));
                    emit Event_6f8f7fd4(msg.sender, address(arg0), 0x80, msg.value, var_a.length);
                }
            }
        }
    }
}