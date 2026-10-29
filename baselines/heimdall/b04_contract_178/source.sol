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
    address public unresolved_fc0c546a;
    bytes32 store_c;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_02099186;
    
    event Event_8be0079c();
    
    /// @custom:selector    0x05ab421d
    /// @custom:signature   Unresolved_05ab421d(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_05ab421d(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(var_e.length > arg1);
        var_a = 0;
        var_c = address(arg0);
        uint256 var_d = arg1;
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        var_a = 0;
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_26ddaebc(var_c); // call
        if (arg1) {
            if (arg1) {
                if (((var_e.length * arg1) / arg1) == var_e.length) {
                    if (!((var_e.length * arg1) + unresolved_02099186) < unresolved_02099186) {
                        unresolved_02099186 = (var_e.length * arg1) + unresolved_02099186;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xa035b1fe
    /// @custom:signature   Unresolved_a035b1fe() public returns (uint256)
    function Unresolved_a035b1fe() public returns (uint256) {
        uint256 var_a = 0;
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_98d5fdca(var_c); // call
        return var_d.length;
    }
    
    /// @custom:selector    0xb52a5851
    /// @custom:signature   Unresolved_b52a5851() public returns (uint256)
    function Unresolved_b52a5851() public returns (uint256) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_c = var_e.length;
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_42966c68(var_c, var_d); // call
        return var_e.length;
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public returns (bool)
    function Unresolved_3ccfd60b() public returns (bool) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(store_c).transfer(address(this).balance);
        return success;
    }
    
    /// @custom:selector    0x1d211d74
    /// @custom:signature   Unresolved_1d211d74() public returns (uint256)
    function Unresolved_1d211d74() public returns (uint256) {
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        return var_e.length;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0xfc3880ae
    /// @custom:signature   Unresolved_fc3880ae() public returns (uint256)
    function Unresolved_fc3880ae() public returns (uint256) {
        uint256 var_a = 0;
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_26ddaebc(var_c); // call
        return var_d.length;
    }
}