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
    address public unresolved_ec556889;
    bytes32 store_a;
    bytes32 store_c;
    bytes32 store_b;
    bytes32 store_e;
    mapping(bytes32 => bytes32) storage_map_f;
    
    
    /// @custom:selector    0x252fc0dc
    /// @custom:signature   Unresolved_252fc0dc() public returns (uint256)
    function Unresolved_252fc0dc() public returns (uint256) {
        uint256 var_c = (0x20 + (0x20 + (0x20 + (0x20 + (0x04 + var_d))))) - (0x04 + var_d);
        require(address(store_a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_a / 0x01).{ value: 0 ether }Unresolved_667e9394(var_c); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x80576f75
    /// @custom:signature   Unresolved_80576f75() public
    function Unresolved_80576f75() public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        address var_b = address(this);
        require(address(store_c / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_c / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(store_c / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_c / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x1b1b6123
    /// @custom:signature   Unresolved_1b1b6123() public returns (uint256)
    function Unresolved_1b1b6123() public returns (uint256) {
        uint256 var_c = (0x20 + (0x20 + (0x20 + (0x20 + (0x04 + var_d))))) - (0x04 + var_d);
        require(address(store_a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_a / 0x01).{ value: 0 ether }Unresolved_667e9394(var_c); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0xb74557d9
    /// @custom:signature   Unresolved_b74557d9(address arg0, address arg1, uint256 arg2) public payable returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_b74557d9(address arg0, address arg1, uint256 arg2) public payable returns (bool) {
        require(address(msg.sender) == (address(store_b / 0x01)));
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(unresolved_ec556889 / 0x01);
        var_c = 0;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_c ether }Unresolved_095ea7b3(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(unresolved_ec556889 / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_095ea7b3(var_b); // call
        if (!ret0.length < 0x20) {
            var_b = address(store_c / 0x01);
            uint256 var_g = 0;
            require(!ret0.length < 0x20);
            require(!(((0x0100 * (!bytes1(store_e))) - 0x01) & (store_e)) / 0x02);
            var_l = 0x03;
            require(0x1f < (((0x0100 * (!bytes1(store_e))) - 0x01) & (store_e) / 0x02));
        }
        require(address(unresolved_ec556889 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_ec556889 / 0x01).{ value: var_g ether }Unresolved_29589f61(var_b); // call
        require(!ret0.length < 0x20);
        var_b = 0x01;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: var_j.length }Unresolved_f39b5b9b(var_b); // call
        require(!ret0.length < 0x20);
        return 0x01;
        require(address(unresolved_ec556889 / 0x01).code.length);
    }
}