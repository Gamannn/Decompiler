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
    uint256 public constant unresolved_54fd4d50 = 1;
    
    address public unresolved_f851a440;
    address public unresolved_6e66f6e9;
    address public unresolved_02d05d3f;
    uint256 public unresolved_ce845d1d;
    address public unresolved_09094f7a;
    string public unresolved_fa4f5511;
    uint256 public unresolved_efca2eed;
    uint256 public unresolved_3ba0b9a9;
    uint256 public unresolved_78e97925;
    
    event Event_eddb53e1();
    event Event_9735b0cb();
    event Event_4f272305();
    
    /// @custom:selector    0xb5558562
    /// @custom:signature   Unresolved_b5558562(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b5558562(address arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        require(!(address(arg0)) == 0);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(var_e.length > 0);
        var_a = 0;
        var_c = address(this);
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_c = address(arg0);
        uint256 var_d = var_e.length;
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        emit Event_eddb53e1(address(arg0), var_e.length);
    }
    
    /// @custom:selector    0x540c755f
    /// @custom:signature   Unresolved_540c755f() public
    function Unresolved_540c755f() public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        require(address(this).balance > 0);
        unresolved_ce845d1d = 0;
        (bool success, bytes memory ret0) = address(unresolved_09094f7a / 0x01).transfer(address(this).balance);
        emit Event_9735b0cb(address(unresolved_09094f7a / 0x01), address(this).balance);
    }
    
    /// @custom:selector    0x5be7cc16
    /// @custom:signature   Unresolved_5be7cc16(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_5be7cc16(address arg0) public {
        require(address(msg.sender) == (address(unresolved_f851a440 / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_f851a440 = (address(arg0) * 0x01) | (uint96(unresolved_f851a440));
        emit Event_4f272305(address(unresolved_f851a440 / 0x01));
    }
    
    /// @custom:selector    0xd2f7265a
    /// @custom:signature   Unresolved_d2f7265a() public payable
    function Unresolved_d2f7265a() public payable {
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(var_e.length > 0);
        require(msg.value > 0x038d7ea4c68000);
        require(unresolved_3ba0b9a9);
        var_a = 0;
        var_c = address(this);
        require(address(unresolved_6e66f6e9 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(!var_e.length < (msg.value / unresolved_3ba0b9a9));
        require(!(unresolved_ce845d1d + msg.value) < unresolved_ce845d1d);
    }
}