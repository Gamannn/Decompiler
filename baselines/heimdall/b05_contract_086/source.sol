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
    address public unresolved_ccfb3ce9;
    uint256 public unresolved_9abced4c;
    bytes32 store_b;
    
    event Event_76e5b587();
    
    /// @custom:selector    0x21141de0
    /// @custom:signature   Unresolved_21141de0() public returns (bool)
    function Unresolved_21141de0() public returns (bool) {
        require(msg.sender == (address(unresolved_ccfb3ce9)), "Only Hero call");
        require(address(this).balance > store_b, "Not enough funds for transaction");
        (bool success, bytes memory ret0) = address(unresolved_ccfb3ce9).transfer(address(this).balance);
        return 0;
        emit Event_76e5b587(address(this).balance);
        unresolved_9abced4c = address(this).balance;
        return 0x01;
    }
}