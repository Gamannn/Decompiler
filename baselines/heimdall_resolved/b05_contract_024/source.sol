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
    uint256 public costWei;
    address public owner;
    bool public enabled;
    
    event UpdateCost(uint256);
    event UpdateEnabled(string);
    event NewText(string, string);
    
    /// @custom:selector    0x30ac3052
    /// @custom:signature   Unresolved_30ac3052(uint256 arg0, uint256 arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_30ac3052(uint256 arg0, uint256 arg1) public view {
        var_c = msg.data[36:36];
        var_a = 0x20 + (var_a + (0x20 * ((arg1 + 0x1f) / 0x20)));
        var_e = msg.data[36:36];
        require(bytes1(enabled));
        require(!msg.value < costWei);
        require(var_a.length == 0);
        require(!var_a.length > 0x20);
        require(!(var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) > 0x20);
        require(!bytes1(var_a.length));
        require(!var_a.length);
        require(!var_a.length > 0x20);
        require(!(var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) > 0x20);
        require(!bytes1(var_a.length));
        emit NewText((0x20 + (0x20 + var_a)) - var_a, (0x20 + ((var_a.length + (0x20 + (0x20 + (0x20 + var_a)))) - (bytes1(var_a.length)))) - var_a, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_k), var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_p));
        emit NewText((0x20 + (0x20 + var_a)) - var_a, (0x20 + ((var_a.length + (0x20 + (0x20 + (0x20 + var_a)))) - (bytes1(var_a.length)))) - var_a, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_k), var_a.length);
    }
    
    /// @custom:selector    0x439766ce
    /// @custom:signature   pauseContract() public
    function pauseContract() public {
        require(address(owner) == (address(msg.sender)));
        enabled = uint248(enabled);
        emit UpdateEnabled(0x20, 0x19, 0x54657874696e6720686173206265656e2064697361626c656400000000000000);
    }
    
    /// @custom:selector    0x367edd32
    /// @custom:signature   enableContract() public
    function enableContract() public {
        require(address(owner) == (address(msg.sender)));
        enabled = 0x01 | (uint248(enabled));
        emit UpdateEnabled(0x20, 0x18, 0x54657874696e6720686173206265656e20656e61626c65640000000000000000);
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x5cb85cd2
    /// @custom:signature   changeCost(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeCost(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        costWei = arg0;
        emit UpdateCost(arg0);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        owner = (address(arg0)) | (uint96(owner));
    }
}