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
    address public unresolved_8da5cb5b;
    uint256 public unresolved_a87d942c;
    bytes32 store_b;
    
    event Event_f8df3114();
    event Event_8be0079c();
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x40a3d246
    /// @custom:signature   Unresolved_40a3d246() public payable
    function Unresolved_40a3d246() public payable {
        require(!msg.value < store_b);
        unresolved_a87d942c = 0x01 + unresolved_a87d942c;
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   Unresolved_715018a6() public
    function Unresolved_715018a6() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        emit Event_f8df3114(address(unresolved_8da5cb5b));
        unresolved_8da5cb5b = uint96(unresolved_8da5cb5b);
    }
}