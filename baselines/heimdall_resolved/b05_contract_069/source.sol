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
    address public sale;
    address public token;
    address public developer;
    
    
    /// @custom:selector    0xb622ab4a
    /// @custom:signature   buyWithFunction(bytes4 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function buyWithFunction(bytes4 arg0) public {
        require(address(sale));
        (bool success, bytes memory ret0) = address(sale).{ gas: gasleft() - 0x8796, value: address(this).balance }adfepixw(); // call
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   buy() public
    function buy() public {
        require(address(sale));
        (bool success, bytes memory ret0) = address(sale).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xe086e5ec
    /// @custom:signature   withdrawETH() public
    function withdrawETH() public {
        require(address(developer) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(developer).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xb8f3b75d
    /// @custom:signature   buyWithAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function buyWithAddress(address arg0) public {
        require(address(developer) == (address(msg.sender)));
        require(address(arg0));
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xfae4a213
    /// @custom:signature   buyWithAddressAndFunction(address arg0, bytes4 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint32", "bytes4", "int32"]
    function buyWithAddressAndFunction(address arg0, bytes4 arg1) public {
        require(address(developer) == (address(msg.sender)));
        require(address(arg0));
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x8796, value: address(this).balance }adfepixw(); // call
    }
    
    /// @custom:selector    0x89476069
    /// @custom:signature   withdrawToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdrawToken(address arg0) public {
        require(address(developer) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        var_a = 0;
        var_c = address(developer);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0x471efe66
    /// @custom:signature   set_addresses(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function set_addresses(address arg0, address arg1) public {
        require(address(developer) == (address(msg.sender)));
        sale = (uint96(sale)) | (address(arg0));
        token = (uint96(token)) | (address(arg1));
    }
}