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
    address public unresolved_67a884e5;
    uint256 public unresolved_8941db65;
    uint256 public unresolved_3197cbb6;
    address public unresolved_06ef53e0;
    address public unresolved_8da5cb5b;
    
    event Event_4dcc0134();
    
    /// @custom:selector    0x1998aeef
    /// @custom:signature   Unresolved_1998aeef() public payable
    function Unresolved_1998aeef() public payable {
        require(msg.value == 0x11c37937e08000);
        require(!unresolved_3197cbb6 == 0);
        require(unresolved_3197cbb6 == 0);
        require(!unresolved_3197cbb6 > block.timestamp);
        unresolved_8941db65 = unresolved_8941db65 - 0x0a;
        unresolved_3197cbb6 = block.timestamp + unresolved_8941db65;
        unresolved_67a884e5 = (address(msg.sender) * 0x01) | (uint96(unresolved_67a884e5));
        emit Event_4dcc0134(address(unresolved_67a884e5 / 0x01), unresolved_3197cbb6, unresolved_8941db65, address(this).balance);
        require(unresolved_8941db65 == 0);
        require(!unresolved_8941db65 == 0);
        unresolved_06ef53e0 = (address(unresolved_67a884e5 / 0x01) * 0x01) | (uint96(unresolved_06ef53e0));
        unresolved_8941db65 = 0x1c20;
        unresolved_3197cbb6 = block.timestamp + unresolved_8941db65;
        unresolved_67a884e5 = (address(msg.sender) * 0x01) | (uint96(unresolved_67a884e5));
        require(0x14);
        emit Event_4dcc0134(address(unresolved_67a884e5 / 0x01), unresolved_3197cbb6, unresolved_8941db65, ((address(this).balance / 0x14) * 0x11) + 0x11c37937e08000);
        require(0x14);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer((address(this).balance / 0x14) * 0x01);
        require(0x0a);
        (bool success, bytes memory ret0) = address(unresolved_06ef53e0 / 0x01).transfer(((address(this).balance - 0x11c37937e08000) / 0x0a) * 0x08);
        if (unresolved_3197cbb6 > block.timestamp) {
            if (unresolved_8941db65 == 0) {
            }
            unresolved_3197cbb6 = block.timestamp + unresolved_8941db65;
            if (unresolved_3197cbb6 == 0) {
                require(unresolved_3197cbb6 > block.timestamp);
            }
        }
    }
}