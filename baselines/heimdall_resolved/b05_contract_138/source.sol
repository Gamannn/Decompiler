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
    address public ownerWallet;
    uint256 public minimum;
    uint256 public stakingRequirement;
    mapping(bytes32 => bytes32) storage_map_b;
    address public owner;
    uint256 public step;
    
    event Bounty(address, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0xf088d547
    /// @custom:signature   buy(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function buy(address arg0) public view {
        require(!msg.value < minimum);
        if (address(arg0) == 0) {
            if (address(arg0) == (address(msg.sender))) {
                require(address(arg0) == 0);
                require(address(arg0) == (address(msg.sender)));
                var_a = address(msg.sender);
                require(storage_map_b[var_a] < stakingRequirement);
                var_a = address(msg.sender);
                require(!storage_map_b[var_a] > 0);
                require(storage_map_b[var_a] > 0);
                require(!storage_map_b[var_a] > block.timestamp);
                var_a = address(msg.sender);
                require(0x3c);
                require(!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1);
                require(storage_map_b[var_a]);
                var_a = address(msg.sender);
                require((storage_map_b[var_a] * step) / storage_map_b[var_a] == step);
            }
        }
        var_a = address(msg.sender);
        if (!(storage_map_b[var_a] + msg.value) < storage_map_b[var_a]) {
            if (address(arg0) == (address(msg.sender))) {
            }
        }
    }
    
    /// @custom:selector    0xc71daccb
    /// @custom:signature   checkBalance() public view
    function checkBalance() public view {
        address var_a = address(msg.sender);
        if (!storage_map_b[var_a] > block.timestamp) {
            if (0x3c) {
                if (!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1) {
                    var_a = address(msg.sender);
                    if (!storage_map_b[var_a] == 0) {
                        if (storage_map_b[var_a]) {
                            if ((storage_map_b[var_a] * step) / storage_map_b[var_a] == step) {
                                var_a = address(msg.sender);
                                if (!storage_map_b[var_a] == 0) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6d435421
    /// @custom:signature   transferOwnership(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0, address arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        emit OwnershipTransferred(address(owner / 0x01), address(arg0));
        owner = (address(arg0) * 0x01) | (uint96(owner));
        ownerWallet = (address(arg1) * 0x01) | (uint96(ownerWallet));
    }
    
    /// @custom:selector    0x0c19f80e
    /// @custom:signature   checkReferral(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkReferral(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x835c1154
    /// @custom:signature   checkInvestments(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkInvestments(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0xf2729d8a
    /// @custom:signature   getMinutes(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getMinutes(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (!storage_map_b[var_a] > block.timestamp) {
            if (0x3c) {
                return (block.timestamp - storage_map_b[var_a]) / 0x3c;
            }
        }
    }
    
    /// @custom:selector    0x4484780b
    /// @custom:signature   checkRecentInvestment(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkRecentInvestment(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x9d9fcc72
    /// @custom:signature   checkWithdrawals(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkWithdrawals(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x943dfef1
    /// @custom:signature   bounty() public
    function bounty() public {
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] < minimum);
        require(!(address(this).balance) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_a]);
        emit Bounty(address(msg.sender), storage_map_b[var_a]);
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public view
    function withdraw() public view {
        address var_a = address(msg.sender);
        if (storage_map_b[var_a] > 0) {
            var_a = address(msg.sender);
            if (!storage_map_b[var_a] > block.timestamp) {
                require(storage_map_b[var_a] > 0);
                require(!storage_map_b[var_a] > block.timestamp);
                var_a = address(msg.sender);
                require(0x3c);
                require(!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1);
                require(storage_map_b[var_a]);
                var_a = address(msg.sender);
                require((storage_map_b[var_a] * step) / storage_map_b[var_a] == step);
            }
        }
    }
    
    /// @custom:selector    0xf8b2cb4f
    /// @custom:signature   getBalance(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getBalance(address arg0) public view {
        address var_a = address(arg0);
        if (!storage_map_b[var_a] > block.timestamp) {
            if (0x3c) {
                if (!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1) {
                    var_a = address(arg0);
                    if (!storage_map_b[var_a] == 0) {
                        if (storage_map_b[var_a]) {
                            if ((storage_map_b[var_a] * step) / storage_map_b[var_a] == step) {
                                var_a = address(arg0);
                                if (!storage_map_b[var_a] == 0) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}