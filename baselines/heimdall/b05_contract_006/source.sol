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
    uint256 public unresolved_0300016f;
    uint256 public unresolved_827c0241;
    address public unresolved_38af3eed;
    
    
    /// @custom:selector    0xd10637a5
    /// @custom:signature   Unresolved_d10637a5() public payable
    function Unresolved_d10637a5() public payable {
        unresolved_0300016f = msg.value + unresolved_0300016f;
    }
    
    /// @custom:selector    0xb22a6c82
    /// @custom:signature   Unresolved_b22a6c82() public view returns (uint256)
    function Unresolved_b22a6c82() public view returns (uint256) {
        if (!unresolved_0300016f > unresolved_827c0241) {
            return 0x01;
            if (!unresolved_0300016f < unresolved_827c0241) {
                return 0x02;
                return 0;
            }
        }
    }
    
    /// @custom:selector    0x2f4a9f85
    /// @custom:signature   Unresolved_2f4a9f85() public
    function Unresolved_2f4a9f85() public {
        (bool success, bytes memory ret0) = address(unresolved_38af3eed).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x22e53ecb
    /// @custom:signature   Unresolved_22e53ecb() public payable
    function Unresolved_22e53ecb() public payable {
        unresolved_827c0241 = msg.value + unresolved_827c0241;
    }
}