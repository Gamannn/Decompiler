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
    uint256 public constant version = 1;
    
    address public admin;
    address public tokenReward;
    address public creator;
    uint256 public currentBalance;
    address public ethWallet;
    string public campaignUrl;
    uint256 public totalDistributed;
    uint256 public exchangeRate;
    uint256 public startTime;
    
    event TokenWithdrawal(address, uint256);
    event PayOut(address, uint256);
    event TransferAdminship(address);
    
    /// @custom:selector    0xb5558562
    /// @custom:signature   tokenWithdraw(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function tokenWithdraw(address arg0) public {
        require(address(msg.sender) == (address(admin / 0x01)));
        require(!(address(arg0)) == 0);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(var_d.length > 0);
        var_a = 0;
        var_c = address(this);
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        var_c = address(arg0);
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        emit TokenWithdrawal(address(arg0), var_d.length);
    }
    
    /// @custom:selector    0x540c755f
    /// @custom:signature   ethWithdraw() public
    function ethWithdraw() public {
        require(address(msg.sender) == (address(admin / 0x01)));
        require(address(this).balance > 0);
        currentBalance = 0;
        (bool success, bytes memory ret0) = address(ethWallet / 0x01).transfer(address(this).balance);
        emit PayOut(address(ethWallet / 0x01), address(this).balance);
    }
    
    /// @custom:selector    0x5be7cc16
    /// @custom:signature   transferAdminship(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferAdminship(address arg0) public {
        require(address(msg.sender) == (address(admin / 0x01)));
        require(!(address(arg0)) == 0);
        admin = (address(arg0) * 0x01) | (uint96(admin));
        emit TransferAdminship(address(admin / 0x01));
    }
    
    /// @custom:selector    0xd2f7265a
    /// @custom:signature   exchange() public payable
    function exchange() public payable {
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(var_d.length > 0);
        require(msg.value > 0x038d7ea4c68000);
        require(exchangeRate);
        var_a = 0;
        var_c = address(this);
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(!var_d.length < (msg.value / exchangeRate));
        require(!(currentBalance + msg.value) < currentBalance);
    }
}