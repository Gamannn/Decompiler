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
    address public relayContractAddress;
    address public tokenContractAddress;
    uint256 public tokenReward;
    address store_e;
    uint256 public version;
    uint256 public saleFee;
    address public owner;
    
    event LicenseSale(bytes32, bytes32, address, address, uint256, uint256, uint256, uint256, bytes4);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0xb23d4854
    /// @custom:signature   setTokenContractAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setTokenContractAddress(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        tokenContractAddress = (address(arg0) * 0x01) | (uint96(tokenContractAddress));
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   withdrawEther() public
    function withdrawEther() public {
        require(address(msg.sender) == (address(store_e / 0x01)));
        (bool success, bytes memory ret0) = address(store_e / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x364083f4
    /// @custom:signature   makeSale(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function makeSale(uint256 arg0) public payable {
        require(!arg0 == 0);
        require(address(relayContractAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(relayContractAddress / 0x01).{ value: 0 ether }registryContractAddress(); // call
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
        require(((msg.value * saleFee) / msg.value) == saleFee);
        require(0x64);
        require(!((msg.value * saleFee) / 0x64) > msg.value);
        emit LicenseSale(address(var_f), address(msg.sender), uint256(var_e), uint256(var_d), var_c.length, block.timestamp, tokenReward, (msg.value * saleFee) / 0x64, uint32(var_n));
        require(address(tokenContractAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContractAddress / 0x01).{ value: 0 ether }owner(); // call
        require(!ret0.length < 0x20);
        var_b = address(var_c.length);
        require(address(tokenContractAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContractAddress / 0x01).{ value: 0 ether }balanceOf(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(var_c.length);
        address var_o = address(this);
        require(address(tokenContractAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContractAddress / 0x01).{ value: 0 ether }allowance(var_b, var_o); // call
        require(!ret0.length < 0x20);
        require(var_c.length < tokenReward);
        require(var_c.length < tokenReward);
        (bool success, bytes memory ret0) = address(var_f).transfer(msg.value - ((msg.value * saleFee) / 0x64));
        var_b = address(var_c.length);
        var_o = address(var_f);
        var_p = tokenReward;
        require(address(tokenContractAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContractAddress / 0x01).{ value: 0 ether }transferFrom(var_b, var_o, var_p); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   transferAnyERC20Token(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferAnyERC20Token(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_b = address(owner / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x2d2bcd37
    /// @custom:signature   setRelayContractAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setRelayContractAddress(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        relayContractAddress = (address(arg0) * 0x01) | (uint96(relayContractAddress));
    }
    
    /// @custom:selector    0x3ab1a494
    /// @custom:signature   setWithdrawAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setWithdrawAddress(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        store_e = (address(arg0) * 0x01) | (uint96(store_e));
    }
    
    /// @custom:selector    0x4fe01d38
    /// @custom:signature   setTokenReward(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTokenReward(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        tokenReward = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        emit OwnershipTransferred(address(owner / 0x01), address(arg0));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
    
    /// @custom:selector    0xbdcafc55
    /// @custom:signature   setSaleFee(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setSaleFee(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        saleFee = arg0;
    }
}