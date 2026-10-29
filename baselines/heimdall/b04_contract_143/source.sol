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
    bytes32 store_a;
    bytes32 store_c;
    bytes32 store_b;
    
    event Event_e01da15a();
    
    /// @custom:selector    0x41c0e1b5
    /// @custom:signature   Unresolved_41c0e1b5() public
    function Unresolved_41c0e1b5() public {
        require(msg.sender == (address(store_a)));
        selfdestruct(address(store_a));
    }
    
    /// @custom:selector    0x6ffcc719
    /// @custom:signature   Unresolved_6ffcc719(uint256 arg0, uint256 arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_6ffcc719(uint256 arg0, uint256 arg1) public payable {
        require(msg.sender == tx.origin);
        require(!arg0 > 0);
        require(!arg0 > 0x06);
        require(!arg1 > 0);
        require(!arg1 > 0x06);
        require(!msg.value < store_b);
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ value: 0 ether }Unresolved_2ee8a4a9(var_b); // call
        require(!ret0.length < 0x20);
        require(0x06);
        require(address(store_c).code.length);
        (bool success, bytes memory ret0) = address(store_c).{ value: 0 ether }Unresolved_bcb8b280(var_b); // call
        require(!ret0.length < 0x20);
        require(0x06);
        require(!(arg0 + arg1) == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(!arg1 == arg0);
        require(!0x07 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(0x06 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(!0x06 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(0x05 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(!0x05 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(!0x0a == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(0x03 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(!0x03 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        var_a = 0x01;
        emit Event_e01da15a(0x01, arg0, arg1, var_a + (var_c.length % 0x06), var_a + (var_c.length % 0x06), msg.value * 0x10);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value * 0x10);
        var_a = 0x01;
        emit Event_e01da15a(0x01, arg0, arg1, var_a + (var_c.length % 0x06), var_a + (var_c.length % 0x06), msg.value * 0x0a);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value * 0x0a);
        require(0x03 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        require(!0x03 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
        var_a = 0x01;
        emit Event_e01da15a(0x01, arg0, arg1, var_a + (var_c.length % 0x06), var_a + (var_c.length % 0x06), msg.value * 0x08);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value * 0x08);
        if (!0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
        }
        if (0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
            if (!0x0a == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
            }
            if (!0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
            }
            if (0x05 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
                if (!0x05 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
                    if (0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
                        if (!0x0a == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06)))) {
                        }
                        require(0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
                    }
                    require(!0x05 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
                    require(0x04 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
                    require(0x06 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
                }
            }
            require(!0x06 == ((0x01 + (var_c.length % 0x06)) + (0x01 + (var_c.length % 0x06))));
            require(!(0x01 + (var_c.length % 0x06)) == (0x01 + (var_c.length % 0x06)));
            require((0x01 + (var_c.length % 0x06)) == 0x01);
        }
        emit Event_e01da15a(0, arg0, arg1, 0x01 + (var_c.length % 0x06), 0x01 + (var_c.length % 0x06), 0);
        require(arg1 > 0);
        require(arg0 > 0);
    }
    
    /// @custom:selector    0x50312c9e
    /// @custom:signature   Unresolved_50312c9e() public view returns (uint256)
    function Unresolved_50312c9e() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0xce3f865f
    /// @custom:signature   Unresolved_ce3f865f(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ce3f865f(uint256 arg0) public {
        require(msg.sender == (address(store_a)));
        require(arg0 < address(this).balance);
        (bool success, bytes memory ret0) = address(store_a).transfer(arg0);
    }
}