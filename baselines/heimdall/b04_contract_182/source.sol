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
    string public constant unresolved_06fdde03 = "Vitalik2X";
    uint256 public constant unresolved_1b3ed722 = 1000000000000000000;
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "V2X";
    
    uint256 public unresolved_8d8d838c;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_bafe7149;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_17634514;
    
    event Event_ae86e1f3();
    event Event_8c5be1e5();
    event Event_ddf252ad();
    
    /// @custom:selector    0xca5fc2e8
    /// @custom:signature   Unresolved_ca5fc2e8(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ca5fc2e8(uint256 arg0) public view returns (uint256) {
        if (!unresolved_8d8d838c == 0) {
            if (unresolved_8d8d838c) {
                if (((unresolved_8d8d838c * arg0) / unresolved_8d8d838c) == arg0) {
                    if (unresolved_bafe7149 > 0) {
                        if (unresolved_bafe7149) {
                            if (!((unresolved_8d8d838c * arg0) / unresolved_bafe7149) == 0) {
                                if ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) {
                                    if ((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) == arg0) {
                                        if (unresolved_bafe7149 > 0) {
                                            if (unresolved_bafe7149) {
                                                if (!((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / unresolved_bafe7149) > ((unresolved_8d8d838c * arg0) / unresolved_bafe7149)) {
                                                    return ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) - ((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / unresolved_bafe7149);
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
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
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
        require(((block.number - unresolved_17634514) / 0x05) > 0x0539);
        var_d = address(msg.sender);
        storage_map_c[var_d] = block.number + ((block.number - unresolved_17634514) / 0x05);
        var_d = address(msg.sender);
        require(storage_map_c[var_d] < (block.number + 0xa410));
        var_d = address(msg.sender);
        storage_map_c[var_d] = block.number + 0xa410;
        require(!(unresolved_18160ddd + arg1) < unresolved_18160ddd);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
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
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0xf7897017
    /// @custom:signature   Unresolved_f7897017(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f7897017(uint256 arg0) public view {
        if (!unresolved_8d8d838c == 0) {
            if (unresolved_8d8d838c) {
                if (((unresolved_8d8d838c * arg0) / unresolved_8d8d838c) == arg0) {
                    if (unresolved_bafe7149 > 0) {
                        if (unresolved_bafe7149) {
                            if (!((unresolved_8d8d838c * arg0) / unresolved_bafe7149) == 0) {
                                if ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) {
                                    if ((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) == arg0) {
                                        if (unresolved_bafe7149 > 0) {
                                            if (unresolved_bafe7149) {
                                                if (!((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / unresolved_bafe7149) > ((unresolved_8d8d838c * arg0) / unresolved_bafe7149)) {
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
    /// @custom:signature   Unresolved_bf65aa91(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_bf65aa91(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0x49169f09
    /// @custom:signature   Unresolved_49169f09() public view
    function Unresolved_49169f09() public view {
        require(msg.value > 0);
        require(!unresolved_bafe7149 == 0);
        require(unresolved_bafe7149);
        require(((unresolved_bafe7149 * msg.value) / unresolved_bafe7149) == msg.value);
        require(unresolved_8d8d838c > 0);
        require(unresolved_8d8d838c);
        require(!((unresolved_bafe7149 * msg.value) / unresolved_8d8d838c) == 0);
        require((unresolved_bafe7149 * msg.value) / unresolved_8d8d838c);
        require((((unresolved_bafe7149 * msg.value) / unresolved_8d8d838c) * msg.value) / ((unresolved_bafe7149 * msg.value) / unresolved_8d8d838c) == msg.value);
        require(unresolved_8d8d838c > 0);
        require(unresolved_8d8d838c);
        require(!((((unresolved_bafe7149 * msg.value) / unresolved_8d8d838c) * msg.value) / unresolved_8d8d838c) > ((unresolved_bafe7149 * msg.value) / unresolved_8d8d838c));
    }
    
    /// @custom:selector    0xa4824d64
    /// @custom:signature   Unresolved_a4824d64() public payable returns (bool)
    function Unresolved_a4824d64() public payable returns (bool) {
        require(msg.value > 0);
        require(!(unresolved_8d8d838c + msg.value) < unresolved_8d8d838c);
        unresolved_8d8d838c = unresolved_8d8d838c + msg.value;
        emit Event_ae86e1f3(address(msg.sender), msg.value);
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        require(arg1 == 0);
        var_a = address(arg0);
        require(storage_map_f[var_a] == 0);
        var_a = address(arg0);
        storage_map_f[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xe086e5ec
    /// @custom:signature   Unresolved_e086e5ec() public
    function Unresolved_e086e5ec() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!unresolved_8d8d838c > (address(this).balance));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(address(this).balance - unresolved_8d8d838c);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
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
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        var_a = address(msg.sender);
        require(!(storage_map_f[var_a] < arg1), "Owner doesnt have enough tokens.");
        if (0x05) {
            if (((block.number - unresolved_17634514) / 0x05) > 0x0539) {
                var_a = address(msg.sender);
                storage_map_f[var_a] = block.number + ((block.number - unresolved_17634514) / 0x05);
                var_a = address(msg.sender);
                if (storage_map_f[var_a] < (block.number + 0xa410)) {
                    var_a = address(msg.sender);
                    storage_map_f[var_a] = block.number + 0xa410;
                    if (!(unresolved_18160ddd + arg1) < unresolved_18160ddd) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xdd7a1722
    /// @custom:signature   Unresolved_dd7a1722() public view returns (bool)
    function Unresolved_dd7a1722() public view returns (bool) {
        address var_a = address(msg.sender);
        return !(!block.number < storage_map_f[var_a]);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0x956283d5
    /// @custom:signature   Unresolved_956283d5(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_956283d5(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_f[var_a]);
        var_a = address(msg.sender);
        storage_map_f[var_a] = storage_map_f[var_a] - arg0;
        var_a = address(this);
        require(!(storage_map_f[var_a] + arg0) < storage_map_f[var_a]);
        var_a = address(this);
        storage_map_f[var_a] = storage_map_f[var_a] + arg0;
        emit Event_ddf252ad(address(msg.sender), address(this), arg0);
        require(0x01);
    }
    
    /// @custom:selector    0x48ca92fc
    /// @custom:signature   Unresolved_48ca92fc(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_48ca92fc(uint256 arg0) public view {
        if (!unresolved_bafe7149 == 0) {
            if (unresolved_bafe7149) {
                if (((unresolved_bafe7149 * arg0) / unresolved_bafe7149) == arg0) {
                    if (unresolved_8d8d838c > 0) {
                        if (unresolved_8d8d838c) {
                            if (!((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) == 0) {
                                if ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) {
                                    if ((((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) * arg0) / ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) == arg0) {
                                        if (unresolved_8d8d838c > 0) {
                                            if (unresolved_8d8d838c) {
                                                if (!((((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) * arg0) / unresolved_8d8d838c) > ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c)) {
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
    /// @custom:signature   Unresolved_2d578a66(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2d578a66(uint256 arg0) public view returns (uint256) {
        if (!unresolved_bafe7149 == 0) {
            if (unresolved_bafe7149) {
                if (((unresolved_bafe7149 * arg0) / unresolved_bafe7149) == arg0) {
                    if (unresolved_8d8d838c > 0) {
                        if (unresolved_8d8d838c) {
                            if (!((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) == 0) {
                                if ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) {
                                    if ((((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) * arg0) / ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) == arg0) {
                                        if (unresolved_8d8d838c > 0) {
                                            if (unresolved_8d8d838c) {
                                                if (!((((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) * arg0) / unresolved_8d8d838c) > ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c)) {
                                                    return ((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) - ((((unresolved_bafe7149 * arg0) / unresolved_8d8d838c) * arg0) / unresolved_8d8d838c);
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
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0x89476069
    /// @custom:signature   Unresolved_89476069(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_89476069(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == (address(this)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(unresolved_8da5cb5b / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x8960c1c7
    /// @custom:signature   Unresolved_8960c1c7(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8960c1c7(uint256 arg0) public view {
        if (!unresolved_8d8d838c == 0) {
            if (unresolved_8d8d838c) {
                if (((unresolved_8d8d838c * arg0) / unresolved_8d8d838c) == arg0) {
                    if (unresolved_bafe7149 > 0) {
                        if (unresolved_bafe7149) {
                            if (!((unresolved_8d8d838c * arg0) / unresolved_bafe7149) == 0) {
                                if ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) {
                                    if ((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / ((unresolved_8d8d838c * arg0) / unresolved_bafe7149) == arg0) {
                                        if (unresolved_bafe7149 > 0) {
                                            if (unresolved_bafe7149) {
                                                if (!((((unresolved_8d8d838c * arg0) / unresolved_bafe7149) * arg0) / unresolved_bafe7149) > ((unresolved_8d8d838c * arg0) / unresolved_bafe7149)) {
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