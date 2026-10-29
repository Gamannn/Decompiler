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
    bool public isOwner;
    address public tokenHolder;
    address public token;
    uint256 public rate;
    
    event Operation(address, uint256, uint256);
    event OwnershipTransferred(address, address);
    event WithdrawEther(address, uint256);
    
    /// @custom:selector    0x522f6815
    /// @custom:signature   withdrawEther(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdrawEther(address arg0, uint256 arg1) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        require(address(arg0));
        require(!arg1 > address(this).balance);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit WithdrawEther(address(arg0), arg1);
    }
    
    /// @custom:selector    0x6cf7ccac
    /// @custom:signature   withdrawTokensTransferFrom(address arg0, address arg1, address arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function withdrawTokensTransferFrom(address arg0, address arg1, address arg2, uint256 arg3) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
    }
    
    /// @custom:selector    0xf29d2f28
    /// @custom:signature   setTokenHolder(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setTokenHolder(address arg0) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        tokenHolder = (address(arg0)) | (uint96(tokenHolder));
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   renounceOwnership() public
    function renounceOwnership() public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        emit OwnershipTransferred(address(isOwner), 0);
        isOwner = uint96(isOwner);
    }
    
    /// @custom:selector    0xf0595dd1
    /// @custom:signature   withdrawTokensTransfer(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function withdrawTokensTransfer(address arg0, address arg1, uint256 arg2) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
    }
    
    /// @custom:selector    0x757b8cf4
    /// @custom:signature   withdrawTokensApprove(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function withdrawTokensApprove(address arg0, address arg1, uint256 arg2) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_095ea7b3(var_b); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
    }
    
    /// @custom:selector    0x34fcf437
    /// @custom:signature   setRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setRate(uint256 arg0) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        rate = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(isOwner)), "Ownable: caller is not the owner");
        var_d = var_d;
        require(address(arg0), "Ownable: new owner is the zero address");
        emit OwnershipTransferred(address(isOwner), address(arg0));
        isOwner = (address(arg0)) | (uint96(isOwner));
    }
    
    /// @custom:selector    0xc0ee0b8a
    /// @custom:signature   Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_c0ee0b8a(address arg0, uint256 arg1, uint256 arg2) public {
        require(!arg2 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(msg.sender == (address(token)), "Invalid token");
        require(arg1, "Insufficient funds");
        require(arg1, "Insufficient funds");
        require(((0x5af3107a4000 * arg1) / arg1) == 0x5af3107a4000, "Insufficient funds");
        require(rate > 0, "Insufficient funds");
        require(rate, "Insufficient funds");
        require(!(((0x5af3107a4000 * arg1) / rate) > address(this).balance), "Insufficient funds");
        (bool success, bytes memory ret0) = address(arg0).transfer((0x5af3107a4000 * arg1) / rate);
        require(!address(tokenHolder));
        address var_e = address(tokenHolder);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ value: 0 ether }Unresolved_a9059cbb(var_e); // call
        require(!ret0.length < 0x20);
        emit Operation(address(arg0), arg1, (0x5af3107a4000 * arg1) / rate);
        emit Operation(address(arg0), arg1, (0x5af3107a4000 * arg1) / rate);
    }
}