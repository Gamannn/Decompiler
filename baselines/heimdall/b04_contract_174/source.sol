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
    uint256 public unresolved_2431676c;
    bytes32 store_c;
    uint256 public unresolved_ce146d3d;
    uint256 public unresolved_17cfd0d6;
    uint256 public unresolved_6b31ee01;
    address public unresolved_8298c5dc;
    uint256 public unresolved_7f5375c1;
    uint256 public unresolved_06e8337f;
    
    
    /// @custom:selector    0x83bd72ba
    /// @custom:signature   Unresolved_83bd72ba() public
    function Unresolved_83bd72ba() public {
        require(msg.sender == (address(store_c / 0x0100)), "Sender not authorized.");
        store_c = uint248(store_c);
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   Unresolved_12065fe0() public view returns (uint256)
    function Unresolved_12065fe0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x9cdb2532
    /// @custom:signature   Unresolved_9cdb2532(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_9cdb2532(uint256 arg0) public payable {
        require(msg.sender == (address(store_c / 0x0100)), "Sender not authorized.");
        require(!arg0 > unresolved_17cfd0d6);
        require((address(this).balance - arg0) > 0);
        (bool success, bytes memory ret0) = address(store_c / 0x0100).transfer(arg0);
        unresolved_17cfd0d6 = unresolved_17cfd0d6 - arg0;
    }
    
    /// @custom:selector    0xd65ab5f2
    /// @custom:signature   Unresolved_d65ab5f2() public
    function Unresolved_d65ab5f2() public {
        require(msg.sender == (address(store_c / 0x0100)), "Sender not authorized.");
        store_c = 0x01 | (uint248(store_c));
    }
}