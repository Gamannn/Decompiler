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
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public tokenBalance;
    uint256 public amountRaised;
    address public beneficiary;
    uint256 public deadline;
    address public tokenReward;
    
    event FundTransfer(address, uint256, bool);
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   safeWithdrawal() public
    function safeWithdrawal() public {
        require(block.timestamp < deadline);
        (bool success, bytes memory ret0) = address(beneficiary / 0x01).transfer(amountRaised);
        emit FundTransfer(address(beneficiary / 0x01), amountRaised, 0);
        uint256 var_b = 0;
        address var_d = address(this);
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_b ether }balanceOf(var_d); // call
        var_d = address(beneficiary / 0x01);
        uint256 var_e = var_f.length;
        require(address(tokenReward / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenReward / 0x01).{ gas: gasleft() - 0x02c6, value: var_b ether }transfer(var_d, var_e); // call
        tokenBalance = 0;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
}