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
    uint256 public constant MINIMUM_DURATION = 1800;
    uint256 public constant DIVIDEND_FUND_FRAC_BOT = 100;
    uint256 public constant DURATION_DECREASE_PER_ETHER = 120;
    uint256 public constant MIN_LEADER_FRAC_BOT = 1000;
    uint256 public constant MIN_LEADER_FRAC_TOP = 5;
    uint256 public constant NEXT_POT_FRAC_BOT = 2;
    uint256 public constant DEVELOPER_FEE_FRAC_BOT = 100;
    uint256 public constant BASE_DURATION = 5400;
    uint256 public constant DIVIDEND_FUND_FRAC_TOP = 20;
    uint256 public constant NEXT_POT_FRAC_TOP = 1;
    uint256 public constant DEVELOPER_FEE_FRAC_TOP = 5;
    
    mapping(bytes32 => bytes32) storage_map_a;
    address public leader;
    uint256 public totalDividendShares;
    uint256 public deadline;
    uint256 public dividendFund;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public round;
    uint256 public pot;
    
    event EarningsWithdrawal(uint256, address, uint256);
    event Winner(uint256, address, uint256, uint256);
    
    /// @custom:selector    0xfc9774c1
    /// @custom:signature   dividendShares(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function dividendShares(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xb73c6ce9
    /// @custom:signature   withdrawEarnings() public
    function withdrawEarnings() public {
        require(!block.timestamp > deadline);
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_c[var_a] > (address(this).balance));
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a]);
        emit EarningsWithdrawal(block.timestamp, address(msg.sender), storage_map_c[var_a]);
        if (!pot == 0) {
            if (pot) {
                if (((pot * 0x01) / pot) == 0x01) {
                    if (0x02) {
                        if (!((pot * 0x01) / 0x02) > pot) {
                            emit Winner(block.timestamp, address(leader / 0x01), pot - ((pot * 0x01) / 0x02), deadline);
                            var_a = address(leader / 0x01);
                            if (!(storage_map_c[var_a] + (pot - ((pot * 0x01) / 0x02))) < storage_map_c[var_a]) {
                                var_a = address(leader / 0x01);
                                var_b = 0x01;
                                storage_map_c[var_a] = storage_map_c[var_a] + (pot - ((pot * 0x01) / 0x02));
                                round = var_b + round;
                                pot = (pot * 0x01) / 0x02;
                                leader = (address(store_g / 0x01) * 0x01) | (uint96(leader));
                                if (0x0de0b6b3a7640000) {
                                    if (!0x78 == 0) {
                                        if (!0x0708 < 0x0708) {
                                            if (!0x0708 > 0x1518) {
                                                if (!0 > 0x1518) {
                                                    if (0x78) {
                                                        if (((0x78 * (pot / 0x0de0b6b3a7640000)) / 0x78) == (pot / 0x0de0b6b3a7640000)) {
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
            }
        }
    }
    
    /// @custom:selector    0x2e92abdd
    /// @custom:signature   withdrawDividends() public
    function withdrawDividends() public {
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_c[var_a] > totalDividendShares);
        require(!dividendFund == 0);
        require(dividendFund);
        require(((dividendFund * storage_map_c[var_a]) / dividendFund) == storage_map_c[var_a]);
        require(totalDividendShares);
        require(!((dividendFund * storage_map_c[var_a]) / totalDividendShares) > (address(this).balance));
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        require(!storage_map_c[var_a] > totalDividendShares);
    }
    
    /// @custom:selector    0x1998aeef
    /// @custom:signature   bid() public view
    function bid() public view {
        if (!block.timestamp > deadline) {
            if (!pot == 0) {
                if (pot) {
                    if (((pot * 0x05) / pot) == 0x05) {
                        if (0x03e8) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x543fd313
    /// @custom:signature   earnings(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function earnings(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
}