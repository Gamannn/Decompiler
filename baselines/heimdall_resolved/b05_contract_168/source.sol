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
    mapping(bytes32 => bytes32) storage_map_h;
    uint256 public deadline;
    address public tokenReward;
    address public beneficiary;
    uint256 public amountRaised;
    mapping(bytes32 => bytes32) storage_map_i;
    bytes32 store_g;
    uint256 public fundingGoal;
    uint256 public price;
    
    event GoalReached(address, uint256);
    event FundTransfer(address, uint256, bool);
    
    /// @custom:selector    0x01cb3b20
    /// @custom:signature   checkGoalReached() public
    function checkGoalReached() public {
        if (block.timestamp < deadline) {
            if (amountRaised < fundingGoal) {
                store_g = 0x0100 | (uint248(store_g));
                store_g = 0x01 | (uint248(store_g));
                emit GoalReached(address(beneficiary), amountRaised);
                store_g = 0x0100 | (uint248(store_g));
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   safeWithdrawal() public
    function safeWithdrawal() public {
        if (block.timestamp < deadline) {
            if (store_g) {
                if (!store_g) {
                    if (!msg.sender == (address(beneficiary))) {
                        (bool success, bytes memory ret0) = address(beneficiary).transfer(amountRaised);
                        store_g = uint248(store_g);
                        emit FundTransfer(address(beneficiary), amountRaised, 0);
                        if (!store_g) {
                            address var_d = msg.sender;
                            storage_map_i[var_d] = 0;
                            if (!storage_map_i[var_d] > 0) {
                                (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_i[var_d]);
                                var_d = msg.sender;
                                storage_map_i[var_d] = storage_map_i[var_d];
                                if (!store_g) {
                                    if (!msg.sender == (address(beneficiary))) {
                                        (bool success, bytes memory ret0) = address(beneficiary).transfer(amountRaised);
                                        store_g = uint248(store_g);
                                        emit FundTransfer(address(beneficiary), amountRaised, 0);
                                        if (!store_g) {
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}