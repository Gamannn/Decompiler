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
    uint256 public constant unresolved_12285576 = 723817179160464490651259150556124321151829860624;
    
    string public unresolved_e43a8897;
    
    event Event_ede7a637();
    
    /// @custom:selector    0xb39ad6e0
    /// @custom:signature   Unresolved_b39ad6e0(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b39ad6e0(uint256 arg0) public view {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(address(msg.sender) == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110);
        require(!bytes1(var_a.length));
        emit Event_ede7a637(address(msg.sender), (0x20 + (0x20 + (0x20 + var_a))) - var_a, 0, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_i));
        emit Event_ede7a637(address(msg.sender), (0x20 + (0x20 + (0x20 + var_a))) - var_a, 0, var_a.length);
    }
    
    /// @custom:selector    0x57ea89b6
    /// @custom:signature   Unresolved_57ea89b6() public
    function Unresolved_57ea89b6() public {
        require(address(msg.sender) == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
        emit Event_ede7a637(address(msg.sender), (0x20 + (0x20 + (0x20 + var_d))) - var_d, 0, 0x22, 0x4f4d47204348454154455220415454454d5054494e4720544f20574954484452, 0x4157000000000000000000000000000000000000000000000000000000000000);
    }
    
    /// @custom:selector    0x3716b8b4
    /// @custom:signature   Unresolved_3716b8b4(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3716b8b4(uint256 arg0) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(address(msg.sender) == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110);
        uint256 var_d = 0;
        require(0x1f < var_a.length);
        unresolved_e43a8897 = 0x01 + (var_a.length + var_a.length);
        require(!var_a.length);
        require(!((0x20 + var_a) + var_a.length) > (0x20 + var_a));
        require(!(keccak256(var_d) + ((0x1f + (((0x0100 * (!bytes1(unresolved_e43a8897))) - 0x01) & (unresolved_e43a8897) / 0x02)) / 0x20)) > keccak256(var_d));
    }
    
    /// @custom:selector    0x2af37ba0
    /// @custom:signature   Unresolved_2af37ba0(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2af37ba0(uint256 arg0) public view {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(!(address(msg.sender)) == 0x7ec915b8d3ffee3deaae5aa90def8ad826d2e110);
        if (!var_a.length) {
            emit Event_ede7a637(address(msg.sender), (0x20 + (0x20 + (0x20 + var_a))) - var_a, msg.value, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_i));
            emit Event_ede7a637(address(msg.sender), (0x20 + (0x20 + (0x20 + var_a))) - var_a, msg.value, var_a.length);
        }
    }
}