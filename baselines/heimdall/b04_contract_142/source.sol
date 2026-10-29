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
    uint256 public unresolved_d06a89a4;
    string public unresolved_e21f37ce;
    uint256 public unresolved_3c8da588;
    address public unresolved_8da5cb5b;
    
    event Event_dcdb622b();
    event Event_8be0079c();
    
    /// @custom:selector    0x4ed3885e
    /// @custom:signature   Unresolved_4ed3885e(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4ed3885e(uint256 arg0) public payable {
        require(!msg.value < unresolved_3c8da588);
        require(!(arg0) > unresolved_d06a89a4);
        emit Event_dcdb622b((0x20 + (0x20 + (0x20 + (0x20 + var_e)))) - var_e, unresolved_3c8da588, unresolved_3c8da588 * 0x02, address(msg.sender), (arg0));
        unresolved_3c8da588 = unresolved_3c8da588 * 0x02;
        var_h = 0x01;
        if (0x1f < (arg0)) {
            unresolved_e21f37ce = var_h + (arg0 + (arg0));
            if (!arg0) {
                if (!((0x20 + (0x04 + arg0)) + (arg0)) > (0x20 + (0x04 + arg0))) {
                    if (!(keccak256(var_h) + ((0x1f + (((0x0100 * (!unresolved_e21f37ce)) - 0x01) & (unresolved_e21f37ce) / 0x02)) / 0x20)) > keccak256(var_h)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0xf3fef3a3
    /// @custom:signature   Unresolved_f3fef3a3(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_f3fef3a3(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(this).balance) < arg1);
        require(!(address(arg0)) == 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
}