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
    address public owner;
    uint256 public minLot;
    uint256 public inRate;
    uint256 public minRate;
    address public token;
    uint256 public leveRage;
    uint256 public outRate;
    
    event Received(address, uint256, uint256);
    event Sent(address, uint256, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x662bca97
    /// @custom:signature   SetInRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function SetInRate(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        inRate = arg0;
    }
    
    /// @custom:selector    0x6f6541e0
    /// @custom:signature   SetLot(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function SetLot(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        minLot = arg0;
    }
    
    /// @custom:selector    0xdb8e9043
    /// @custom:signature   SetOutRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function SetOutRate(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        outRate = arg0;
    }
    
    /// @custom:selector    0x992ee874
    /// @custom:signature   WithdrawToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function WithdrawToken(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        uint256 var_a = 0;
        address var_c = address(owner / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0xa923c109
    /// @custom:signature   ChangeToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ChangeToken(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        token = (address(arg0) * 0x01) | (uint96(token));
    }
    
    /// @custom:selector    0x0a1e9f5e
    /// @custom:signature   TokensOut() public payable
    function TokensOut() public payable {
        require(!outRate == 0);
        require(outRate);
        require(!(msg.value / outRate) < minLot);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(var_d.length > 0);
        require(!msg.value > (var_d.length * outRate));
        require(!(msg.value - (var_d.length * outRate)) > 0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - (var_d.length * outRate));
        var_a = 0;
        var_c = address(msg.sender);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(var_d.length);
        outRate = outRate + ((msg.value / outRate) * leveRage);
        inRate = inRate + ((msg.value / outRate) * leveRage);
        uint256 var_b = msg.value;
        emit Sent(address(msg.sender), msg.value, var_b / outRate);
    }
    
    /// @custom:selector    0x2a5b51c3
    /// @custom:signature   TokensIn(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function TokensIn(uint256 arg0) public {
        require(!inRate == 0);
        require(inRate);
        require(!arg0 > (address(this).balance / inRate));
        require(!(address(this).balance / inRate) < minLot);
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }gasprice_bit_ether(var_c); // call
        require(var_f.length);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((address(this).balance / inRate) * inRate);
        require((inRate - ((address(this).balance / inRate) * leveRage)) < minRate);
        emit Received(address(msg.sender), (address(this).balance / inRate) * inRate, (address(this).balance) / inRate);
        inRate = inRate - ((address(this).balance / inRate) * leveRage);
        outRate = outRate - ((address(this).balance / inRate) * leveRage);
        emit Received(address(msg.sender), (address(this).balance / inRate) * inRate, (address(this).balance) / inRate);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        emit OwnershipTransferred(address(owner / 0x01), address(arg0));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
    
    /// @custom:selector    0x384db9fc
    /// @custom:signature   WithdrawEther(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function WithdrawEther(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(this).balance) < arg0);
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer(arg0);
    }
}