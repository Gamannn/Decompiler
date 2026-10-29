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
    address public unresolved_02d05d3f;
    uint256 public unresolved_3c8da588;
    address public unresolved_b42072e4;
    uint256 public unresolved_1b3ed722;
    
    event Event_cd639e6c();
    event Event_545ae0f6();
    
    /// @custom:selector    0xb597e784
    /// @custom:signature   Unresolved_b597e784(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b597e784(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_02d05d3f / 0x01)));
        require(!bytes1(unresolved_b42072e4 / 0x010000000000000000000000000000000000000000));
        unresolved_3c8da588 = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0x75e01780
    /// @custom:signature   Unresolved_75e01780() public returns (bool)
    function Unresolved_75e01780() public returns (bool) {
        require(address(msg.sender) == (address(unresolved_02d05d3f / 0x01)));
        unresolved_b42072e4 = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_b42072e4));
        return 0x01;
    }
    
    /// @custom:selector    0xd05c78da
    /// @custom:signature   Unresolved_d05c78da(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d05c78da(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(!arg0 == 0);
        require(arg0);
        require(((arg0 * arg1) / arg0) == arg1);
        return arg0 * arg1;
        return 0;
    }
    
    /// @custom:selector    0xfe389e09
    /// @custom:signature   Unresolved_fe389e09() public
    function Unresolved_fe389e09() public {
        require(address(msg.sender) == (address(unresolved_02d05d3f / 0x01)));
        require(!bytes1(unresolved_b42072e4 / 0x010000000000000000000000000000000000000000));
        selfdestruct(address(msg.sender));
    }
    
    /// @custom:selector    0x1927a754
    /// @custom:signature   Unresolved_1927a754() public returns (bool)
    function Unresolved_1927a754() public returns (bool) {
        require(address(msg.sender) == (address(unresolved_02d05d3f / 0x01)));
        require(!bytes1(unresolved_b42072e4 / 0x010000000000000000000000000000000000000000));
        (bool success, bytes memory ret0) = address(unresolved_02d05d3f / 0x01).transfer(address(this).balance);
        return 0;
        emit Event_cd639e6c(address(this).balance);
        return 0x01;
    }
    
    /// @custom:selector    0xb5931f7c
    /// @custom:signature   Unresolved_b5931f7c(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b5931f7c(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(arg1 > 0);
        require(arg1);
        require(arg1);
        require(arg0 == ((arg1 * (arg0 / arg1)) + (arg0 % arg1)));
        return arg0 / arg1;
    }
    
    /// @custom:selector    0xdb40e896
    /// @custom:signature   Unresolved_db40e896() public returns (bool)
    function Unresolved_db40e896() public returns (bool) {
        require(address(msg.sender) == (address(unresolved_02d05d3f / 0x01)));
        unresolved_b42072e4 = (0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_b42072e4));
        return 0x01;
    }
    
    /// @custom:selector    0xef1706ce
    /// @custom:signature   Unresolved_ef1706ce() public returns (bool)
    function Unresolved_ef1706ce() public returns (bool) {
        require(address(msg.sender) == (address(unresolved_02d05d3f / 0x01)));
        require(!bytes1(unresolved_b42072e4 / 0x010000000000000000000000000000000000000000));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_b42072e4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_b42072e4 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_a = 0;
        var_c = address(unresolved_02d05d3f / 0x01);
        uint256 var_d = var_e.length;
        require(address(unresolved_b42072e4 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_b42072e4 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        if (!var_e.length) {
            return 0;
            emit Event_545ae0f6(address(this).balance);
            return 0x01;
        }
    }
}