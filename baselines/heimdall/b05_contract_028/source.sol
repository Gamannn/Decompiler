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
    address public unresolved_dfa93d64;
    address public unresolved_82edaf94;
    uint256 public unresolved_6e66f6e9;
    address store_e;
    uint256 public unresolved_54fd4d50;
    uint256 public unresolved_178021e3;
    address public unresolved_8da5cb5b;
    
    event Event_4105f8c7();
    event Event_8be0079c();
    
    /// @custom:selector    0xb23d4854
    /// @custom:signature   Unresolved_b23d4854(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b23d4854(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_82edaf94 = (address(arg0) * 0x01) | (uint96(unresolved_82edaf94));
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   Unresolved_7362377b() public
    function Unresolved_7362377b() public {
        require(address(msg.sender) == (address(store_e / 0x01)));
        (bool success, bytes memory ret0) = address(store_e / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x364083f4
    /// @custom:signature   Unresolved_364083f4(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_364083f4(uint256 arg0) public payable {
        require(!arg0 == 0);
        require(address(unresolved_dfa93d64 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_dfa93d64 / 0x01).{ value: 0 ether }Unresolved_6793d383(var_b); // call
        require(!ret0.length < 0x20);
        uint256 var_b = arg0;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).{ value: 0 ether }Unresolved_720ed642(var_b); // call
        require(!ret0.length < 0xa0);
        require(!msg.value < var_c.length);
        require(uint256(var_d) == 0);
        require(uint256(var_e) == 0);
        require(address(var_f) == 0);
        require(!(uint32(var_g)) == 0);
        require(!msg.value == 0);
        require(msg.value);
        require(((msg.value * unresolved_178021e3) / msg.value) == unresolved_178021e3);
        require(0x64);
        require(!((msg.value * unresolved_178021e3) / 0x64) > msg.value);
        emit Event_4105f8c7(address(var_f), address(msg.sender), uint256(var_e), uint256(var_d), var_c.length, block.timestamp, unresolved_6e66f6e9, (msg.value * unresolved_178021e3) / 0x64, uint32(var_n));
        require(address(unresolved_82edaf94 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_82edaf94 / 0x01).{ value: 0 ether }Unresolved_8da5cb5b(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(var_c.length);
        require(address(unresolved_82edaf94 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_82edaf94 / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b, var_o); // call
        require(!ret0.length < 0x20);
        var_b = address(var_c.length);
        address var_o = address(this);
        require(address(unresolved_82edaf94 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_82edaf94 / 0x01).{ value: 0 ether }Unresolved_dd62ed3e(var_b, var_o, var_p); // call
        require(!ret0.length < 0x20);
        require(var_c.length < unresolved_6e66f6e9);
        require(var_c.length < unresolved_6e66f6e9);
        (bool success, bytes memory ret0) = address(var_f).transfer(msg.value - ((msg.value * unresolved_178021e3) / 0x64));
        var_b = address(var_c.length);
        var_o = address(var_f);
        var_p = unresolved_6e66f6e9;
        require(address(unresolved_82edaf94 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_82edaf94 / 0x01).{ value: 0 ether }Unresolved_23b872dd(var_b, var_o, var_p, var_q); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_b = address(unresolved_8da5cb5b / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x2d2bcd37
    /// @custom:signature   Unresolved_2d2bcd37(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2d2bcd37(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_dfa93d64 = (address(arg0) * 0x01) | (uint96(unresolved_dfa93d64));
    }
    
    /// @custom:selector    0x3ab1a494
    /// @custom:signature   Unresolved_3ab1a494(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3ab1a494(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        store_e = (address(arg0) * 0x01) | (uint96(store_e));
    }
    
    /// @custom:selector    0x4fe01d38
    /// @custom:signature   Unresolved_4fe01d38(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4fe01d38(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_6e66f6e9 = arg0;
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
    
    /// @custom:selector    0xbdcafc55
    /// @custom:signature   Unresolved_bdcafc55(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_bdcafc55(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_178021e3 = arg0;
    }
}