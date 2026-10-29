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
    
    
    /// @custom:selector    0x5ee58efc
    /// @custom:signature   Unresolved_5ee58efc() public
    function Unresolved_5ee58efc() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xa5749710
    /// @custom:signature   Unresolved_a5749710() public view returns (uint256)
    function Unresolved_a5749710() public view returns (uint256) {
        return address(this).balance;
    }
}