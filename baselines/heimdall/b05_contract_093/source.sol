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
    bytes32 store_j;
    address public unresolved_25765f82;
    bytes32 store_c;
    bytes32 store_b;
    bytes32 store_e;
    bytes32 store_h;
    address store_g;
    bytes32 store_f;
    mapping(bytes32 => bytes32) storage_map_d;
    bytes32 store_i;
    
    
    /// @custom:selector    0x37286752
    /// @custom:signature   Unresolved_37286752(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_37286752(address arg0) public view returns (uint256) {
        return ;
    }
    
    /// @custom:selector    0x047acfaf
    /// @custom:signature   Unresolved_047acfaf(address arg0) public view returns (bytes memory)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_047acfaf(address arg0) public view returns (bytes memory) {
        return ;
    }
    
    /// @custom:selector    0x0a681c59
    /// @custom:signature   Unresolved_0a681c59(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_0a681c59(address arg0, uint256 arg1) public {
        var_a = 0x20 + var_a;
        require(store_e);
        require(!address(arg0));
        address var_d = msg.sender;
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_d); // call
        require(!address(arg0));
        require(var_a.length);
    }
    
    /// @custom:selector    0x3f843bae
    /// @custom:signature   Unresolved_3f843bae(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3f843bae(address arg0) public {
        require(!msg.sender ^ store_f);
        store_g = address(arg0);
    }
    
    /// @custom:selector    0x4bb8596e
    /// @custom:signature   Unresolved_4bb8596e() public
    function Unresolved_4bb8596e() public {
        require(!msg.sender ^ store_g);
        store_h = 0;
        store_i = 0x01;
        store_f = store_g;
    }
    
    /// @custom:selector    0x058d7c97
    /// @custom:signature   Unresolved_058d7c97() public returns (uint256)
    function Unresolved_058d7c97() public returns (uint256) {
        var_a = (((((var_a + 0x20) + var_a.length) + 0x20) + 0x20) + 0x20) + 0x20;
        assembly { addr := create(0, var_a + 0x20, ((((((var_a + 0x20) + var_a.length) + 0x20) + 0x20) + 0x20) + 0x20) - (var_a + 0x20), msg.sender) }
        require(245);
        unresolved_25765f82 = 245;
        store_j = 0x01;
        return ;
    }
}