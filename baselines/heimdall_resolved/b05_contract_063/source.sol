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
    address public tokenReward;
    uint256 public price;
    address public owner;
    uint256 public amountRaised;
    uint256 public amountRaisedPhase;
    
    event FundTransfer(address, uint256, bool);
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   destroy() public
    function destroy() public {
        require(address(owner) == (address(msg.sender)));
        selfdestruct(address(owner));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xf5074f41
    /// @custom:signature   destroyAndSend(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function destroyAndSend(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        selfdestruct(address(arg0));
    }
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   safeWithdrawal() public
    function safeWithdrawal() public {
        require(address(owner) == (address(msg.sender)));
        amountRaisedPhase = 0;
        emit FundTransfer(address(owner), amountRaisedPhase, 0);
        (bool success, bytes memory ret0) = address(owner).transfer(amountRaisedPhase);
    }
}