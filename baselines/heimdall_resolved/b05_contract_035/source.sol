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
    mapping(bytes32 => bytes32) storage_map_e;
    address public owner;
    uint256 public totalAirDropToken;
    address public collectorAddress;
    address public tokenRewardContract;
    
    event Burn(uint256);
    event Additional(uint256);
    event CollectAirDropTokenBack(address, uint256);
    
    /// @custom:selector    0x6e56dce5
    /// @custom:signature   collectEtherBack() public
    function collectEtherBack() public {
        require(msg.sender == (address(owner)));
        require(address(this).balance > 0);
        require(address(collectorAddress));
        (bool success, bytes memory ret0) = address(collectorAddress).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        require(arg0 > 0);
        require(!arg0 > totalAirDropToken);
        totalAirDropToken = totalAirDropToken - arg0;
        emit Burn(arg0);
    }
    
    /// @custom:selector    0xe2edfc20
    /// @custom:signature   collectAirDropTokenBack(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function collectAirDropTokenBack(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        require(0 < totalAirDropToken);
        require(address(collectorAddress));
        require(!arg0 > 0);
        address var_b = address(collectorAddress);
        require(address(tokenRewardContract).code.length);
        (bool success, bytes memory ret0) = address(tokenRewardContract).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        emit CollectAirDropTokenBack(address(collectorAddress), arg0);
        var_b = address(collectorAddress);
        require(address(tokenRewardContract).code.length);
        (bool success, bytes memory ret0) = address(tokenRewardContract).{ value: 0 ether }many_msg_babbage(var_b); // call
        require(!ret0.length < 0x20);
        totalAirDropToken = 0;
        emit CollectAirDropTokenBack(address(collectorAddress), arg0);
    }
    
    /// @custom:selector    0xc489744b
    /// @custom:signature   getTokenBalance(address arg0, address arg1) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function getTokenBalance(address arg0, address arg1) public returns (uint256) {
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xfea7bcfb
    /// @custom:signature   additional(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function additional(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        require(arg0 > 0);
        require(!(arg0 + totalAirDropToken) < totalAirDropToken);
        totalAirDropToken = arg0 + totalAirDropToken;
        emit Additional(arg0);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x19583b05
    /// @custom:signature   modifyCollectorAddress(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function modifyCollectorAddress(address arg0) public returns (bool) {
        require(msg.sender == (address(owner)));
        collectorAddress = (address(arg0)) | (uint96(collectorAddress));
        return 0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        owner = (address(arg0)) | (uint96(owner));
    }
    
    /// @custom:selector    0x64e2ec50
    /// @custom:signature   collectOtherTokens(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function collectOtherTokens(address arg0) public returns (bool) {
        require(msg.sender == (address(owner)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(collectorAddress);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
}