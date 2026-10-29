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
    address public destErc20;
    address public owner;
    address public kyberContract;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x05a10028
    /// @custom:signature   burn(uint256 arg0, uint256 arg1, uint256 arg2) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0, uint256 arg1, uint256 arg2) public returns (uint256) {
        require(!arg0);
        require(!arg0 < address(this).balance);
        require(arg1);
        require(arg2);
        var_b = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee;
        uint256 var_c = address(this).balance;
        uint256 var_h = 0;
        require(address(kyberContract).code.length);
        (bool success, bytes memory ret0) = address(kyberContract).{ value: var_c }Unresolved_cb3c28c7(var_b); // call
        require(!ret0.length < 0x20);
        uint256 var_b = var_i.length;
        require(address(destErc20).code.length);
        (bool success, bytes memory ret0) = address(destErc20).{ value: var_h ether }Unresolved_42966c68(var_b); // call
        return var_i.length;
        require(arg2);
        var_b = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee;
        var_c = address(this).balance;
        var_h = 0;
        require(address(kyberContract).code.length);
        (bool success, bytes memory ret0) = address(kyberContract).{ value: var_c }Unresolved_cb3c28c7(var_b); // call
        require(!ret0.length < 0x20);
        var_b = var_i.length;
        require(address(destErc20).code.length);
        (bool success, bytes memory ret0) = address(destErc20).{ value: var_h ether }Unresolved_42966c68(var_b); // call
        return var_i.length;
        require(arg1);
        require(arg2);
        require(address(kyberContract).code.length);
        require(arg2);
        require(address(kyberContract).code.length);
        if (!arg0) {
        }
    }
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   destroy() public
    function destroy() public {
        require(msg.sender == (address(owner)));
        selfdestruct(address(owner));
    }
    
    /// @custom:selector    0xabd188a8
    /// @custom:signature   setKyberNetworkContract(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setKyberNetworkContract(address arg0) public {
        require(msg.sender == (address(owner)));
        kyberContract = (address(arg0)) | (uint96(kyberContract));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        require(address(arg0));
        emit OwnershipTransferred(address(owner), address(arg0));
        owner = (address(arg0)) | (uint96(owner));
    }
    
    /// @custom:selector    0xf5074f41
    /// @custom:signature   destroyAndSend(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function destroyAndSend(address arg0) public {
        require(msg.sender == (address(owner)));
        selfdestruct(address(arg0));
    }
}