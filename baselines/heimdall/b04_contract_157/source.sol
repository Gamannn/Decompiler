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
    string public constant unresolved_06fdde03 = "crypto-youCollect";
    bool public constant unresolved_1051db34 = 0xBool(true);
    string public constant unresolved_95d89b41 = "CYC";
    bytes public constant unresolved_a3f4df7e = 0xBytes([99, 114, 121, 112, 116, 111, 45, 121, 111, 117, 67, 111, 108, 108, 101, 99, 116]);
    bytes public constant unresolved_f76f8d78 = 0xBytes([67, 89, 67]);
    
    address public unresolved_0a0f8168;
    address public unresolved_b047fb50;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_18160ddd;
    bytes32 store_e;
    bytes32 store_g;
    bytes32 store_f;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public unresolved_05e45546;
    
    event Event_c5c93bdc();
    event Event_8c5be1e5();
    event Event_ddf252ad();
    
    /// @custom:selector    0x27d7874c
    /// @custom:signature   Unresolved_27d7874c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27d7874c(address arg0) public {
        require(address(msg.sender) == (address(unresolved_0a0f8168 / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_0a0f8168 = (address(arg0) * 0x01) | (uint96(unresolved_0a0f8168));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        uint256 var_a = arg1;
        require(address(msg.sender) == (address(storage_map_b[var_a] / 0x01)));
        require(!(address(arg0)) == 0);
        var_a = address(arg0);
        storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
        var_a = arg1;
        storage_map_b[var_a] = (address(arg0) * 0x01) | (uint96(storage_map_b[var_a]));
        require(address(msg.sender) == 0);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
        var_a = arg1;
        storage_map_b[var_a] = uint96(storage_map_b[var_a]);
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0xb2e6ceeb
    /// @custom:signature   Unresolved_b2e6ceeb(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b2e6ceeb(uint256 arg0) public {
        require(!(address(msg.sender)) == 0);
        var_a = arg0;
        require(address(storage_map_b[var_a] / 0x01) == (address(msg.sender)));
        var_a = address(msg.sender);
        storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
        var_a = arg0;
        storage_map_b[var_a] = (address(msg.sender) * 0x01) | (uint96(storage_map_b[var_a]));
        require(address(storage_map_b[var_a] / 0x01) == 0);
        var_a = address(storage_map_b[var_a] / 0x01);
        storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
        var_a = arg0;
        storage_map_b[var_a] = uint96(storage_map_b[var_a]);
        emit Event_ddf252ad(address(storage_map_b[var_a] / 0x01), address(msg.sender), arg0);
        emit Event_ddf252ad(address(storage_map_b[var_a] / 0x01), address(msg.sender), arg0);
    }
    
    /// @custom:selector    0x0b7e9c44
    /// @custom:signature   Unresolved_0b7e9c44(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0b7e9c44(address arg0) public {
        require(address(msg.sender) == (address(unresolved_0a0f8168 / 0x01)));
        require(address(msg.sender) == (address(unresolved_b047fb50 / 0x01)));
        require(!(address(arg0)) == 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
        (bool success, bytes memory ret0) = address(unresolved_0a0f8168 / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public {
        uint256 var_a = arg2;
        require(address(arg0) == (address(storage_map_b[var_a] / 0x01)));
        var_a = arg2;
        require(address(storage_map_b[var_a] / 0x01) == (address(arg1)));
        require(!(address(arg1)) == 0);
        var_a = address(arg1);
        storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
        var_a = arg2;
        storage_map_b[var_a] = (address(arg1) * 0x01) | (uint96(storage_map_b[var_a]));
        require(address(arg0) == 0);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
        var_a = arg2;
        storage_map_b[var_a] = uint96(storage_map_b[var_a]);
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
    }
    
    /// @custom:selector    0x60d1ce36
    /// @custom:signature   Unresolved_60d1ce36(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_60d1ce36(uint256 arg0) public view returns (address) {
        uint256 var_b = arg0;
        return address(storage_map_d[var_b] / 0x01);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0xefef39a1
    /// @custom:signature   Unresolved_efef39a1(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_efef39a1(uint256 arg0) public payable {
        var_a = arg0;
        require(!storage_map_b[var_a] == 0);
        require(!(address(msg.sender)) == 0);
        require(!msg.value < storage_map_b[var_a]);
        if (!storage_map_b[var_a] == 0) {
            if (storage_map_b[var_a]) {
                if ((storage_map_b[var_a] * 0x5e) / storage_map_b[var_a] == 0x5e) {
                    if (0x64) {
                        require(storage_map_b[var_a]);
                        require((storage_map_b[var_a] * 0x5e) / storage_map_b[var_a] == 0x5e);
                        require(0x64);
                    }
                    require(!storage_map_b[var_a] > msg.value);
                    require(!storage_map_b[var_a] < store_e);
                }
                require(!storage_map_b[var_a] < store_f);
            }
        }
        var_a = arg0;
        storage_map_b[var_a] = store_g;
        unresolved_18160ddd = 0x01 + unresolved_18160ddd;
        emit Event_c5c93bdc(arg0, store_g, unresolved_18160ddd);
        require(!(address(msg.sender)) == 0);
    }
    
    /// @custom:selector    0xb9186d7d
    /// @custom:signature   Unresolved_b9186d7d(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b9186d7d(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        if (!storage_map_b[var_a] == 0) {
            return storage_map_b[var_a];
            return store_g;
        }
    }
    
    /// @custom:selector    0xad731de7
    /// @custom:signature   Unresolved_ad731de7(uint256 arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_ad731de7(uint256 arg0, address arg1, uint256 arg2) public {
        require(address(msg.sender) == (address(unresolved_b047fb50 / 0x01)));
        uint256 var_a = arg0;
        require(address(storage_map_b[var_a] / 0x01) == 0);
        require(unresolved_05e45546 < 0x1388);
        if (!(address(arg1)) == 0) {
            if (arg2 > 0) {
                unresolved_05e45546 = 0x01 + unresolved_05e45546;
                var_a = arg0;
                storage_map_b[var_a] = arg2;
                unresolved_18160ddd = 0x01 + unresolved_18160ddd;
                emit Event_c5c93bdc(arg0, arg2, unresolved_18160ddd);
                var_a = address(arg1);
                storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
                var_a = arg0;
                storage_map_b[var_a] = (address(arg1) * 0x01) | (uint96(storage_map_b[var_a]));
                if (0 == 0) {
                    var_a = 0;
                    storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
                    var_a = arg0;
                    storage_map_b[var_a] = uint96(storage_map_b[var_a]);
                    emit Event_ddf252ad(0, address(arg1), arg0);
                    emit Event_ddf252ad(0, address(arg1), arg0);
                    unresolved_05e45546 = 0x01 + unresolved_05e45546;
                    var_a = arg0;
                    storage_map_b[var_a] = store_g;
                    unresolved_18160ddd = 0x01 + unresolved_18160ddd;
                    emit Event_c5c93bdc(arg0, store_g, unresolved_18160ddd);
                    var_a = address(arg1);
                    storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
                    var_a = arg0;
                    storage_map_b[var_a] = (address(arg1) * 0x01) | (uint96(storage_map_b[var_a]));
                    if (0 == 0) {
                        var_a = 0;
                        storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
                        var_a = arg0;
                        storage_map_b[var_a] = uint96(storage_map_b[var_a]);
                        emit Event_ddf252ad(0, address(arg1), arg0);
                        emit Event_ddf252ad(0, address(arg1), arg0);
                        if (arg2 > 0) {
                            unresolved_05e45546 = 0x01 + unresolved_05e45546;
                            var_a = arg0;
                            storage_map_b[var_a] = arg2;
                            unresolved_18160ddd = 0x01 + unresolved_18160ddd;
                            emit Event_c5c93bdc(arg0, arg2, unresolved_18160ddd);
                            var_a = address(unresolved_b047fb50 / 0x01);
                            storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
                            var_a = arg0;
                            storage_map_b[var_a] = (address(unresolved_b047fb50 / 0x01) * 0x01) | (uint96(storage_map_b[var_a]));
                            if (0 == 0) {
                                var_a = 0;
                                storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
                                var_a = arg0;
                                storage_map_b[var_a] = uint96(storage_map_b[var_a]);
                                emit Event_ddf252ad(0, address(unresolved_b047fb50 / 0x01), arg0);
                                emit Event_ddf252ad(0, address(unresolved_b047fb50 / 0x01), arg0);
                                unresolved_05e45546 = 0x01 + unresolved_05e45546;
                                var_a = arg0;
                                storage_map_b[var_a] = store_g;
                                unresolved_18160ddd = 0x01 + unresolved_18160ddd;
                                emit Event_c5c93bdc(arg0, store_g, unresolved_18160ddd);
                                var_a = address(unresolved_b047fb50 / 0x01);
                                storage_map_b[var_a] = 0x01 + storage_map_b[var_a];
                                var_a = arg0;
                                storage_map_b[var_a] = (address(unresolved_b047fb50 / 0x01) * 0x01) | (uint96(storage_map_b[var_a]));
                                if (0 == 0) {
                                    var_a = 0;
                                    storage_map_b[var_a] = storage_map_b[var_a] - 0x01;
                                    var_a = arg0;
                                    storage_map_b[var_a] = uint96(storage_map_b[var_a]);
                                    emit Event_ddf252ad(0, address(unresolved_b047fb50 / 0x01), arg0);
                                    emit Event_ddf252ad(0, address(unresolved_b047fb50 / 0x01), arg0);
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x2ba73c15
    /// @custom:signature   Unresolved_2ba73c15(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2ba73c15(address arg0) public {
        require(address(msg.sender) == (address(unresolved_0a0f8168 / 0x01)));
        require(!(address(arg0)) == 0);
        unresolved_b047fb50 = (address(arg0) * 0x01) | (uint96(unresolved_b047fb50));
    }
    
    /// @custom:selector    0xc61b06ae
    /// @custom:signature   Unresolved_c61b06ae(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c61b06ae(uint256 arg0) public view returns (address) {
        uint256 var_b = arg0;
        return address(storage_map_d[var_b] / 0x01);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public {
        uint256 var_a = arg1;
        require(address(msg.sender) == (address(storage_map_b[var_a] / 0x01)));
        var_a = arg1;
        storage_map_b[var_a] = (address(arg0) * 0x01) | (uint96(storage_map_b[var_a]));
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0x6352211e
    /// @custom:signature   Unresolved_6352211e(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6352211e(uint256 arg0) public view returns (address) {
        uint256 var_a = arg0;
        require(!(address(storage_map_b[var_a] / 0x01)) == 0);
        return address(storage_map_b[var_a] / 0x01);
    }
    
    /// @custom:selector    0x72d99675
    /// @custom:signature   Unresolved_72d99675(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_72d99675(uint256 arg0) public view returns (bytes memory) {
        var_a = arg0;
        if (!storage_map_b[var_a] == 0) {
            if (!storage_map_b[var_a] < store_e) {
                if (!storage_map_b[var_a] == 0) {
                    if (storage_map_b[var_a]) {
                        if ((storage_map_b[var_a] * 0xc8) / storage_map_b[var_a] == 0xc8) {
                            if (0x5e) {
                                return abi.encodePacked(arg0, storage_map_b[var_a], address(storage_map_b[var_a] / 0x01), (storage_map_b[var_a] * 0xc8) / 0x5e);
                                if (!storage_map_b[var_a] < store_f) {
                                    if (!storage_map_b[var_a] == 0) {
                                    }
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
}