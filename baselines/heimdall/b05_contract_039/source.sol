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
    address public unresolved_521eb273;
    address public unresolved_8da5cb5b;
    address public unresolved_fc0c546a;
    uint256 public unresolved_05f6d329;
    uint256 public unresolved_f9f8bdb7;
    
    event Event_ba6a2b9c();
    event Event_ae6f5501();
    event Event_d15ca2e2();
    event Event_8be0079c();
    
    /// @custom:selector    0x74e7493b
    /// @custom:signature   Unresolved_74e7493b(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_74e7493b(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 > 0);
        unresolved_f9f8bdb7 = arg0;
        emit Event_ae6f5501(address(msg.sender), arg0);
    }
    
    /// @custom:selector    0xf04961ba
    /// @custom:signature   Unresolved_f04961ba(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f04961ba(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!arg0 > (address(this).balance));
        (bool success, bytes memory ret0) = address(unresolved_521eb273 / 0x01).transfer(arg0);
        emit Event_ba6a2b9c(arg0);
    }
    
    /// @custom:selector    0xce0befcf
    /// @custom:signature   Unresolved_ce0befcf() public returns (uint256)
    function Unresolved_ce0befcf() public returns (uint256) {
        address var_b = address(this);
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xd56b2889
    /// @custom:signature   Unresolved_d56b2889() public
    function Unresolved_d56b2889() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(this);
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(unresolved_8da5cb5b / 0x01);
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        emit Event_d15ca2e2();
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
    }
}