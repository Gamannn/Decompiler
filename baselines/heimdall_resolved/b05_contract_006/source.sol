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
    uint256 public amountContributedForBlueTeam;
    uint256 public amountContributedForRedTeam;
    address public beneficiary;
    
    
    /// @custom:selector    0xd10637a5
    /// @custom:signature   contributeBlue() public payable
    function contributeBlue() public payable {
        amountContributedForBlueTeam = msg.value + amountContributedForBlueTeam;
    }
    
    /// @custom:selector    0xb22a6c82
    /// @custom:signature   whoIsWinning() public view returns (uint256)
    function whoIsWinning() public view returns (uint256) {
        if (!amountContributedForBlueTeam > amountContributedForRedTeam) {
            return 0x01;
            if (!amountContributedForBlueTeam < amountContributedForRedTeam) {
                return 0x02;
                return 0;
            }
        }
    }
    
    /// @custom:selector    0x2f4a9f85
    /// @custom:signature   claimDonation() public
    function claimDonation() public {
        (bool success, bytes memory ret0) = address(beneficiary).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x22e53ecb
    /// @custom:signature   contributeRed() public payable
    function contributeRed() public payable {
        amountContributedForRedTeam = msg.value + amountContributedForRedTeam;
    }
}