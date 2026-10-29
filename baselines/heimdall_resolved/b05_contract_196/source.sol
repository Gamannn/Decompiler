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
    uint256 store_a;
    address public owner;
    bytes32 store_b;
    bytes32 store_e;
    bytes32 store_d;
    
    event LogReferralInvestment(address, address, uint256);
    event LogNewWave(uint256);
    event LogInvestment(address, uint256);
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(!store_a > block.timestamp);
        require(!(address(this).balance) < 0x016345785d8a0000);
        address var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_7aaa3470(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_d573a003(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length == 0);
        require(0x2710 > 0);
        require(0x2710);
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_04ee65c0(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length > block.timestamp);
        require(0x015180 > 0);
        require(0x015180);
        require(var_c.length);
        require(((var_c.length * var_c.length) / var_c.length) == var_c.length);
        assembly { addr := create(0, var_c, (0x069e + var_c) - var_c) }
        require(240);
        store_b = (address(240) * 0x01) | (uint96(store_b));
        store_a = block.timestamp + 0x093a80;
        emit LogNewWave(store_a);
    }
    
    /// @custom:selector    0xe8b5e51f
    /// @custom:signature   invest() public payable
    function invest() public payable {
        require(!store_a > block.timestamp);
        require(0x64);
        (bool success, bytes memory ret0) = address(store_d / 0x01).transfer((msg.value * 0x05) / 0x64);
        require(0x0a);
        (bool success, bytes memory ret0) = address(store_e / 0x01).transfer(msg.value / 0x0a);
        address var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_d573a003(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length > 0);
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_ace97922(var_b); // call
        require(!msg.data.length == 0x14);
        uint256 var_c = var_c + (0x20 + (((0x1f + msg.data.length) / 0x20) * 0x20));
        require(address(var_f) == (address(msg.sender)));
        emit LogInvestment(address(msg.sender), msg.value);
        require(0x14);
        (bool success, bytes memory ret0) = address(var_f).transfer(msg.value / 0x14);
        emit LogReferralInvestment(address(msg.sender), address(var_f), msg.value);
        emit LogInvestment(address(msg.sender), msg.value);
        emit LogInvestment(address(msg.sender), msg.value);
        require(!store_a > block.timestamp);
        require(!(address(this).balance) < 0x016345785d8a0000);
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_7aaa3470(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_d573a003(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length == 0);
        require(0x2710 > 0);
        require(0x2710);
        var_b = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_04ee65c0(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length > block.timestamp);
        require(0x015180 > 0);
        require(0x015180);
        require(var_c.length);
        require(((var_c.length * var_c.length) / var_c.length) == var_c.length);
        assembly { addr := create(0, var_c, (0x069e + var_c) - var_c) }
        require(240);
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   renounceOwnership() public
    function renounceOwnership() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = 0 | (uint96(owner));
    }
    
    /// @custom:selector    0xffdd5cf1
    /// @custom:signature   getInfo(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getInfo(address arg0) public {
        address var_b = address(arg0);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_d573a003(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(arg0);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_7aaa3470(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(arg0);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_d573a003(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length == 0);
        require(0x2710 > 0);
        require(0x2710);
        var_b = address(arg0);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).{ value: 0 ether }Unresolved_04ee65c0(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length > block.timestamp);
        require(0x015180 > 0);
        require(0x015180);
        require(var_c.length);
        require(((var_c.length * var_c.length) / var_c.length) == var_c.length);
    }
}