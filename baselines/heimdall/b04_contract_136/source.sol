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
    bool public unresolved_8f32d59b;
    address public unresolved_420a83e7;
    address public unresolved_fc0c546a;
    uint256 public unresolved_2c4e722e;
    
    event Event_ad407fe1();
    event Event_8be0079c();
    event Event_db35132c();
    
    /// @custom:selector    0x522f6815
    /// @custom:signature   Unresolved_522f6815(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_522f6815(address arg0, uint256 arg1) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        require(address(arg0));
        require(!arg1 > address(this).balance);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Event_db35132c(address(arg0), arg1);
    }
    
    /// @custom:selector    0x6cf7ccac
    /// @custom:signature   Unresolved_6cf7ccac(address arg0, address arg1, address arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_6cf7ccac(address arg0, address arg1, address arg2, uint256 arg3) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
    }
    
    /// @custom:selector    0xf29d2f28
    /// @custom:signature   Unresolved_f29d2f28(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f29d2f28(address arg0) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        unresolved_420a83e7 = (address(arg0)) | (uint96(unresolved_420a83e7));
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   Unresolved_715018a6() public
    function Unresolved_715018a6() public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        emit Event_8be0079c(address(unresolved_8f32d59b), 0);
        unresolved_8f32d59b = uint96(unresolved_8f32d59b);
    }
    
    /// @custom:selector    0xf0595dd1
    /// @custom:signature   Unresolved_f0595dd1(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_f0595dd1(address arg0, address arg1, uint256 arg2) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
    }
    
    /// @custom:selector    0x757b8cf4
    /// @custom:signature   Unresolved_757b8cf4(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_757b8cf4(address arg0, address arg1, uint256 arg2) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_095ea7b3(var_b); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
    }
    
    /// @custom:selector    0x34fcf437
    /// @custom:signature   Unresolved_34fcf437(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_34fcf437(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        unresolved_2c4e722e = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8f32d59b)), "Ownable: caller is not the owner");
        var_d = var_d;
        require(address(arg0), "Ownable: new owner is the zero address");
        emit Event_8be0079c(address(unresolved_8f32d59b), address(arg0));
        unresolved_8f32d59b = (address(arg0)) | (uint96(unresolved_8f32d59b));
    }
    
    /// @custom:selector    0xc0ee0b8a
    /// @custom:signature   Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public {
        require(!arg2 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(msg.sender == (address(unresolved_fc0c546a)), "Invalid token");
        require(arg1, "Insufficient funds");
        require(arg1, "Insufficient funds");
        require(((0x5af3107a4000 * arg1) / arg1) == 0x5af3107a4000, "Insufficient funds");
        require(unresolved_2c4e722e > 0, "Insufficient funds");
        require(unresolved_2c4e722e, "Insufficient funds");
        require(!(((0x5af3107a4000 * arg1) / unresolved_2c4e722e) > address(this).balance), "Insufficient funds");
        (bool success, bytes memory ret0) = address(arg0).transfer((0x5af3107a4000 * arg1) / unresolved_2c4e722e);
        require(!address(unresolved_420a83e7));
        address var_e = address(unresolved_420a83e7);
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ value: 0 ether }Unresolved_a9059cbb(var_e); // call
        require(!ret0.length < 0x20);
        emit Event_ad407fe1(address(arg0), arg1, (0x5af3107a4000 * arg1) / unresolved_2c4e722e);
        emit Event_ad407fe1(address(arg0), arg1, (0x5af3107a4000 * arg1) / unresolved_2c4e722e);
    }
}