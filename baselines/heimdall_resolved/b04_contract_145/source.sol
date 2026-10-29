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
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    bytes32 store_a;
    uint256 public finalTimestampOfBonusPeriod;
    address store_b;
    address public fundariaTokenBuyAddress;
    
    event BonusWithdrawn(address, uint256);
    event AccountFilledWithBonus(address, uint256, int256);
    
    /// @custom:selector    0x0812cfbf
    /// @custom:signature   registerInvestorAccount(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function registerInvestorAccount(address arg0) public {
        if (address(store_a) == (address(msg.sender))) {
            if (!(address(store_b)) == (address(msg.sender))) {
                address var_a = address(arg0);
                storage_map_c[var_a] = 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
            }
        }
    }
    
    /// @custom:selector    0x3f4e95d7
    /// @custom:signature   investorsAccounts(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function investorsAccounts(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x2d20fbf3
    /// @custom:signature   ownedBonus(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ownedBonus(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_d[var_b];
    }
    
    /// @custom:selector    0x36199817
    /// @custom:signature   setFinalTimestampOfBonusPeriod(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setFinalTimestampOfBonusPeriod(uint256 arg0) public {
        if (!(address(store_a)) == (address(msg.sender))) {
            if (!finalTimestampOfBonusPeriod) {
                if (!arg0 < finalTimestampOfBonusPeriod) {
                    finalTimestampOfBonusPeriod = arg0;
                    if (finalTimestampOfBonusPeriod) {
                        finalTimestampOfBonusPeriod = arg0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x111b30a7
    /// @custom:signature   setFundariaTokenBuyAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setFundariaTokenBuyAddress(address arg0) public {
        if (!(address(store_a)) == (address(msg.sender))) {
            fundariaTokenBuyAddress = (address(arg0)) | (uint96(fundariaTokenBuyAddress));
        }
    }
    
    /// @custom:selector    0x66de84ec
    /// @custom:signature   withdrawBonus() public
    function withdrawBonus() public {
        address var_a = address(msg.sender);
        if (!storage_map_c[var_a] > 0) {
            if (!block.timestamp > finalTimestampOfBonusPeriod) {
                var_a = address(msg.sender);
                storage_map_c[var_a] = 0;
                emit BonusWithdrawn(address(msg.sender), storage_map_c[var_a]);
                (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a]);
            }
        }
    }
    
    /// @custom:selector    0x68be948d
    /// @custom:signature   setRegisteringContractAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setRegisteringContractAddress(address arg0) public {
        if (!(address(store_a)) == (address(msg.sender))) {
            store_b = (address(arg0)) | (uint96(store_b));
        }
    }
    
    /// @custom:selector    0x3ad9248c
    /// @custom:signature   fillInvestorAccountWithBonus(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function fillInvestorAccountWithBonus(address arg0) public {
        address var_a = address(msg.sender);
        if (!storage_map_c[var_a] > 0) {
            var_a = address(arg0);
            if (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == storage_map_c[var_a]) {
                if (!0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == storage_map_c[var_a]) {
                    var_a = address(msg.sender);
                    storage_map_c[var_a] = 0;
                    var_a = address(arg0);
                    if (!0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff == storage_map_c[var_a]) {
                        var_a = address(arg0);
                        storage_map_c[var_a] = storage_map_c[var_a] + storage_map_c[var_a];
                        emit AccountFilledWithBonus(address(arg0), storage_map_c[var_a], storage_map_c[var_a] + storage_map_c[var_a]);
                        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_c[var_a]);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x7db91595
    /// @custom:signature   setOwnedBonus() public payable
    function setOwnedBonus() public payable {
        if (!(address(fundariaTokenBuyAddress)) == (address(msg.sender))) {
            address var_a = address(tx.origin);
            storage_map_c[var_a] = msg.value + storage_map_c[var_a];
        }
    }
}