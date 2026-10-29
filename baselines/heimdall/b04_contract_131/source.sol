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
    address public unresolved_8da5cb5b;
    uint256 public unresolved_afbd3b7f;
    uint256 public unresolved_880fc14c;
    uint256 public unresolved_0cb60443;
    address public unresolved_fc0c546a;
    uint256 public unresolved_c42edf88;
    uint256 public unresolved_26cb2257;
    
    event Event_74cf3d18();
    event Event_6356739d();
    event Event_8be0079c();
    
    /// @custom:selector    0x662bca97
    /// @custom:signature   Unresolved_662bca97(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_662bca97(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_880fc14c = arg0;
    }
    
    /// @custom:selector    0x6f6541e0
    /// @custom:signature   Unresolved_6f6541e0(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6f6541e0(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 > 0);
        unresolved_afbd3b7f = arg0;
    }
    
    /// @custom:selector    0xdb8e9043
    /// @custom:signature   Unresolved_db8e9043(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_db8e9043(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_26cb2257 = arg0;
    }
    
    /// @custom:selector    0x992ee874
    /// @custom:signature   Unresolved_992ee874(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_992ee874(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        uint256 var_a = 0;
        address var_c = address(unresolved_8da5cb5b / 0x01);
        uint256 var_d = arg1;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0xa923c109
    /// @custom:signature   Unresolved_a923c109(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a923c109(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_fc0c546a = (address(arg0) * 0x01) | (uint96(unresolved_fc0c546a));
    }
    
    /// @custom:selector    0x0a1e9f5e
    /// @custom:signature   Unresolved_0a1e9f5e() public payable
    function Unresolved_0a1e9f5e() public payable {
        require(!unresolved_26cb2257 == 0);
        require(unresolved_26cb2257);
        require(!(msg.value / unresolved_26cb2257) < unresolved_afbd3b7f);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(var_e.length > 0);
        require(!msg.value > (var_e.length * unresolved_26cb2257));
        require(!(msg.value - (var_e.length * unresolved_26cb2257)) > 0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - (var_e.length * unresolved_26cb2257));
        var_a = 0;
        var_c = address(msg.sender);
        uint256 var_d = msg.value / unresolved_26cb2257;
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
        unresolved_26cb2257 = unresolved_26cb2257 + ((msg.value / unresolved_26cb2257) * unresolved_c42edf88);
        unresolved_880fc14c = unresolved_880fc14c + ((msg.value / unresolved_26cb2257) * unresolved_c42edf88);
        uint256 var_b = msg.value;
        emit Event_6356739d(address(msg.sender), msg.value, var_b / unresolved_26cb2257);
    }
    
    /// @custom:selector    0x2a5b51c3
    /// @custom:signature   Unresolved_2a5b51c3(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2a5b51c3(uint256 arg0) public {
        require(!unresolved_880fc14c == 0);
        require(unresolved_880fc14c);
        require(!arg0 > (address(this).balance / unresolved_880fc14c));
        require(!(address(this).balance / unresolved_880fc14c) < unresolved_afbd3b7f);
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        address var_d = address(this);
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_23b872dd(var_c, var_d); // call
        require(var_f.length);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((address(this).balance / unresolved_880fc14c) * unresolved_880fc14c);
        require((unresolved_880fc14c - ((address(this).balance / unresolved_880fc14c) * unresolved_c42edf88)) < unresolved_0cb60443);
        emit Event_74cf3d18(address(msg.sender), (address(this).balance / unresolved_880fc14c) * unresolved_880fc14c, (address(this).balance) / unresolved_880fc14c);
        unresolved_880fc14c = unresolved_880fc14c - ((address(this).balance / unresolved_880fc14c) * unresolved_c42edf88);
        unresolved_26cb2257 = unresolved_26cb2257 - ((address(this).balance / unresolved_880fc14c) * unresolved_c42edf88);
        emit Event_74cf3d18(address(msg.sender), (address(this).balance / unresolved_880fc14c) * unresolved_880fc14c, (address(this).balance) / unresolved_880fc14c);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x384db9fc
    /// @custom:signature   Unresolved_384db9fc(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_384db9fc(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(this).balance) < arg0);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(arg0);
    }
}