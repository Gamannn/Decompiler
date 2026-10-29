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
    string public constant name = "Vitalik2X";
    uint256 public constant multiplier = 1000000000000000000;
    uint256 public constant decimals = 18;
    string public constant symbol = "V2X";
    
    uint256 public mainPotETHBalance;
    uint256 public totalSupply;
    uint256 public tokenSliceCap;
    address public owner;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public creationBlock;
    
    event DonatedETH(address, uint256);
    event Approval(address, address, uint256);
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0xca5fc2e8
    /// @custom:signature   ethSliceAmount(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ethSliceAmount(uint256 arg0) public view returns (uint256) {
        if (!mainPotETHBalance == 0) {
            if (mainPotETHBalance) {
                if (((mainPotETHBalance * arg0) / mainPotETHBalance) == arg0) {
                    if (tokenSliceCap > 0) {
                        if (tokenSliceCap) {
                            if (!((mainPotETHBalance * arg0) / tokenSliceCap) == 0) {
                                if ((mainPotETHBalance * arg0) / tokenSliceCap) {
                                    if ((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / ((mainPotETHBalance * arg0) / tokenSliceCap) == arg0) {
                                        if (tokenSliceCap > 0) {
                                            if (tokenSliceCap) {
                                                if (!((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / tokenSliceCap) > ((mainPotETHBalance * arg0) / tokenSliceCap)) {
                                                    return ((mainPotETHBalance * arg0) / tokenSliceCap) - ((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / tokenSliceCap);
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
    
    /// @custom:selector    0xbe45fd62
    /// @custom:signature   Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(!(address(arg0) == (address(this))), "Address is still locked.");
        address var_d = address(msg.sender);
        require(!(block.number < storage_map_c[var_d]), "Address is still locked.");
        require(!(address(arg0)) == (address(this)));
        var_d = address(msg.sender);
        require(!arg1 > storage_map_c[var_d]);
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] - arg1;
        var_d = address(arg0);
        require(!(storage_map_c[var_d] + arg1) < storage_map_c[var_d]);
        var_d = address(arg0);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        require(0x01);
        require(!(address(arg0).code.length) > 0);
        return 0x01;
        var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_c0ee0b8a(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        var_d = address(msg.sender);
        require(!(storage_map_c[var_d] < arg1), "Owner doesnt have enough tokens.");
        require(0x05);
        require(((block.number - creationBlock) / 0x05) > 0x0539);
        var_d = address(msg.sender);
        storage_map_c[var_d] = block.number + ((block.number - creationBlock) / 0x05);
        var_d = address(msg.sender);
        require(storage_map_c[var_d] < (block.number + 0xa410));
        var_d = address(msg.sender);
        storage_map_c[var_d] = block.number + 0xa410;
        require(!(totalSupply + arg1) < totalSupply);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!(block.number < storage_map_f[var_a]), "Address is still locked.");
        require(!(address(arg0)) == 0);
        require(!(address(arg1)) == 0);
        require(!(address(arg1)) == (address(this)));
        var_a = address(arg1);
        require(!(storage_map_f[var_a] + arg2) < storage_map_f[var_a]);
        var_a = address(arg1);
        storage_map_f[var_a] = storage_map_f[var_a] + arg2;
        var_a = address(arg0);
        require(!arg2 > storage_map_f[var_a]);
        var_a = address(arg0);
        storage_map_f[var_a] = storage_map_f[var_a] - arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_f[var_a]);
        var_a = address(msg.sender);
        storage_map_f[var_a] = storage_map_f[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0xf7897017
    /// @custom:signature   ethSlicePercentage(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ethSlicePercentage(uint256 arg0) public view {
        if (!mainPotETHBalance == 0) {
            if (mainPotETHBalance) {
                if (((mainPotETHBalance * arg0) / mainPotETHBalance) == arg0) {
                    if (tokenSliceCap > 0) {
                        if (tokenSliceCap) {
                            if (!((mainPotETHBalance * arg0) / tokenSliceCap) == 0) {
                                if ((mainPotETHBalance * arg0) / tokenSliceCap) {
                                    if ((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / ((mainPotETHBalance * arg0) / tokenSliceCap) == arg0) {
                                        if (tokenSliceCap > 0) {
                                            if (tokenSliceCap) {
                                                if (!((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / tokenSliceCap) > ((mainPotETHBalance * arg0) / tokenSliceCap)) {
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
    
    /// @custom:selector    0xbf65aa91
    /// @custom:signature   blockLockOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function blockLockOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0x49169f09
    /// @custom:signature   buyTokensFromPot() public view
    function buyTokensFromPot() public view {
        require(msg.value > 0);
        require(!tokenSliceCap == 0);
        require(tokenSliceCap);
        require(((tokenSliceCap * msg.value) / tokenSliceCap) == msg.value);
        require(mainPotETHBalance > 0);
        require(mainPotETHBalance);
        require(!((tokenSliceCap * msg.value) / mainPotETHBalance) == 0);
        require((tokenSliceCap * msg.value) / mainPotETHBalance);
        require((((tokenSliceCap * msg.value) / mainPotETHBalance) * msg.value) / ((tokenSliceCap * msg.value) / mainPotETHBalance) == msg.value);
        require(mainPotETHBalance > 0);
        require(mainPotETHBalance);
        require(!((((tokenSliceCap * msg.value) / mainPotETHBalance) * msg.value) / mainPotETHBalance) > ((tokenSliceCap * msg.value) / mainPotETHBalance));
    }
    
    /// @custom:selector    0xa4824d64
    /// @custom:signature   donateETHToMainPot() public payable returns (bool)
    function donateETHToMainPot() public payable returns (bool) {
        require(msg.value > 0);
        require(!(mainPotETHBalance + msg.value) < mainPotETHBalance);
        mainPotETHBalance = mainPotETHBalance + msg.value;
        emit DonatedETH(address(msg.sender), msg.value);
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        require(arg1 == 0);
        var_a = address(arg0);
        require(storage_map_f[var_a] == 0);
        var_a = address(arg0);
        storage_map_f[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xe086e5ec
    /// @custom:signature   withdrawETH() public
    function withdrawETH() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!mainPotETHBalance > (address(this).balance));
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer(address(this).balance - mainPotETHBalance);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!(block.number < storage_map_f[var_a]), "Address is still locked.");
        require(!(address(arg0) == (address(this))), "Owner doesnt have enough tokens.");
        var_a = address(msg.sender);
        require(!(arg1 > storage_map_f[var_a]), "Owner doesnt have enough tokens.");
        var_a = address(msg.sender);
        storage_map_f[var_a] = storage_map_f[var_a] - arg1;
        var_a = address(arg0);
        require(!((storage_map_f[var_a] + arg1) < storage_map_f[var_a]), "Owner doesnt have enough tokens.");
        var_a = address(arg0);
        storage_map_f[var_a] = storage_map_f[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        var_a = address(msg.sender);
        require(!(storage_map_f[var_a] < arg1), "Owner doesnt have enough tokens.");
        if (0x05) {
            if (((block.number - creationBlock) / 0x05) > 0x0539) {
                var_a = address(msg.sender);
                storage_map_f[var_a] = block.number + ((block.number - creationBlock) / 0x05);
                var_a = address(msg.sender);
                if (storage_map_f[var_a] < (block.number + 0xa410)) {
                    var_a = address(msg.sender);
                    storage_map_f[var_a] = block.number + 0xa410;
                    if (!(totalSupply + arg1) < totalSupply) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xdd7a1722
    /// @custom:signature   accountLocked() public view returns (bool)
    function accountLocked() public view returns (bool) {
        address var_a = address(msg.sender);
        return !(!block.number < storage_map_f[var_a]);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0x956283d5
    /// @custom:signature   donateTokensToMainPot(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function donateTokensToMainPot(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_f[var_a]);
        var_a = address(msg.sender);
        storage_map_f[var_a] = storage_map_f[var_a] - arg0;
        var_a = address(this);
        require(!(storage_map_f[var_a] + arg0) < storage_map_f[var_a]);
        var_a = address(this);
        storage_map_f[var_a] = storage_map_f[var_a] + arg0;
        emit Transfer(address(msg.sender), address(this), arg0);
        require(0x01);
    }
    
    /// @custom:selector    0x48ca92fc
    /// @custom:signature   tokenSlicePercentage(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function tokenSlicePercentage(uint256 arg0) public view {
        if (!tokenSliceCap == 0) {
            if (tokenSliceCap) {
                if (((tokenSliceCap * arg0) / tokenSliceCap) == arg0) {
                    if (mainPotETHBalance > 0) {
                        if (mainPotETHBalance) {
                            if (!((tokenSliceCap * arg0) / mainPotETHBalance) == 0) {
                                if ((tokenSliceCap * arg0) / mainPotETHBalance) {
                                    if ((((tokenSliceCap * arg0) / mainPotETHBalance) * arg0) / ((tokenSliceCap * arg0) / mainPotETHBalance) == arg0) {
                                        if (mainPotETHBalance > 0) {
                                            if (mainPotETHBalance) {
                                                if (!((((tokenSliceCap * arg0) / mainPotETHBalance) * arg0) / mainPotETHBalance) > ((tokenSliceCap * arg0) / mainPotETHBalance)) {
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
    
    /// @custom:selector    0x2d578a66
    /// @custom:signature   tokenSliceAmount(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function tokenSliceAmount(uint256 arg0) public view returns (uint256) {
        if (!tokenSliceCap == 0) {
            if (tokenSliceCap) {
                if (((tokenSliceCap * arg0) / tokenSliceCap) == arg0) {
                    if (mainPotETHBalance > 0) {
                        if (mainPotETHBalance) {
                            if (!((tokenSliceCap * arg0) / mainPotETHBalance) == 0) {
                                if ((tokenSliceCap * arg0) / mainPotETHBalance) {
                                    if ((((tokenSliceCap * arg0) / mainPotETHBalance) * arg0) / ((tokenSliceCap * arg0) / mainPotETHBalance) == arg0) {
                                        if (mainPotETHBalance > 0) {
                                            if (mainPotETHBalance) {
                                                if (!((((tokenSliceCap * arg0) / mainPotETHBalance) * arg0) / mainPotETHBalance) > ((tokenSliceCap * arg0) / mainPotETHBalance)) {
                                                    return ((tokenSliceCap * arg0) / mainPotETHBalance) - ((((tokenSliceCap * arg0) / mainPotETHBalance) * arg0) / mainPotETHBalance);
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
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0x89476069
    /// @custom:signature   withdrawToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdrawToken(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == (address(this)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(owner / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x8960c1c7
    /// @custom:signature   sellTokensToPot(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function sellTokensToPot(uint256 arg0) public view {
        if (!mainPotETHBalance == 0) {
            if (mainPotETHBalance) {
                if (((mainPotETHBalance * arg0) / mainPotETHBalance) == arg0) {
                    if (tokenSliceCap > 0) {
                        if (tokenSliceCap) {
                            if (!((mainPotETHBalance * arg0) / tokenSliceCap) == 0) {
                                if ((mainPotETHBalance * arg0) / tokenSliceCap) {
                                    if ((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / ((mainPotETHBalance * arg0) / tokenSliceCap) == arg0) {
                                        if (tokenSliceCap > 0) {
                                            if (tokenSliceCap) {
                                                if (!((((mainPotETHBalance * arg0) / tokenSliceCap) * arg0) / tokenSliceCap) > ((mainPotETHBalance * arg0) / tokenSliceCap)) {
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