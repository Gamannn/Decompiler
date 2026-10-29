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
    uint256 public constant payto3 = 498383821875289942524483039351262496828776920833;
    uint256 public constant payto1 = 445042738978614185711745616914823443312577058417;
    uint256 public constant payto2 = 1219215734855115398575518112240499899414816544142;
    uint256 public constant share2 = 100;
    uint256 public constant share1 = 800;
    uint256 public constant share3 = 5;
    uint256 public constant token = 793866678931770544722948401055383085860008407606;
    
    address public owner;
    uint256 public sellPrice;
    uint256 public minLot;
    
    event GotTokens(address, uint256, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0xa4b910fb
    /// @custom:signature   WithdrawToken(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function WithdrawToken(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        uint256 var_a = 0;
        address var_c = address(owner / 0x01);
        require(address(0x8b0e368af9d27252121205b1db24d9e48f62b236).code.length);
        (bool success, bytes memory ret0) = address(0x8b0e368af9d27252121205b1db24d9e48f62b236).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        return var_e.length;
    }
    
    /// @custom:selector    0x4f5539c0
    /// @custom:signature   SetPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function SetPrice(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        sellPrice = arg0 * 0xe8d4a51000;
    }
    
    /// @custom:selector    0xe4942930
    /// @custom:signature   SetMinLot(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function SetMinLot(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 < 0x05);
        minLot = arg0;
    }
    
    /// @custom:selector    0x41852eb2
    /// @custom:signature   BuyToken() public payable
    function BuyToken() public payable {
        require(sellPrice);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(0x8b0e368af9d27252121205b1db24d9e48f62b236).code.length);
        (bool success, bytes memory ret0) = address(0x8b0e368af9d27252121205b1db24d9e48f62b236).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(!msg.value > (var_d.length * sellPrice));
        require(!(msg.value - (var_d.length * sellPrice)) > 0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - (var_d.length * sellPrice));
        require(!(msg.value / sellPrice) > minLot);
        var_a = 0;
        var_c = address(msg.sender);
        require(address(0x8b0e368af9d27252121205b1db24d9e48f62b236).code.length);
        (bool success, bytes memory ret0) = address(0x8b0e368af9d27252121205b1db24d9e48f62b236).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(var_d.length);
        require(0x03e8);
        (bool success, bytes memory ret0) = address(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671).transfer((msg.value * 0x0320) / 0x03e8);
        require(0x03e8);
        (bool success, bytes memory ret0) = address(0xd58f863de3bb877f24996291cc3c659b3550d58e).transfer((msg.value * 0x64) / 0x03e8);
        require(0x03e8);
        (bool success, bytes memory ret0) = address(0x574c4db1e399859753a09d65b6c5586429663701).transfer((msg.value * 0x05) / 0x03e8);
        uint256 var_b = msg.value;
        emit GotTokens(address(msg.sender), msg.value, var_b / sellPrice);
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
    /// @custom:signature   WithdrawEther(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function WithdrawEther(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        if (address(this).balance < arg0) {
            return 0;
            (bool success, bytes memory ret0) = address(owner / 0x01).transfer(arg0);
            return success;
        }
    }
}