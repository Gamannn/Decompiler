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
    string public constant unresolved_06fdde03 = "Synereo-ERC20";
    uint256 public constant unresolved_313ce567 = 18;
    string public constant unresolved_95d89b41 = "AMP";
    
    mapping(bytes32 => bytes32) storage_map_h;
    address store_a;
    bool public unresolved_c108d542;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_d8a54360;
    uint256 public unresolved_cbcb2e23;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_efca2eed;
    uint256 public unresolved_d207b7aa;
    
    event Event_7f95d919();
    event Event_8c5be1e5();
    event Event_ddf252ad();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        require(address(msg.sender) == (address(store_a / 0x01)));
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!msg.data.length < 0x44);
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x68f8fc10
    /// @custom:signature   Unresolved_68f8fc10(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_68f8fc10(address arg0, uint256 arg1) public {
        require(!bytes1(unresolved_c108d542 / 0x01));
        require(!unresolved_d207b7aa == 0);
        require(unresolved_d207b7aa);
        require(((unresolved_d207b7aa * arg1) / unresolved_d207b7aa) == arg1);
        require(0x0de0b6b3a7640000);
        require(arg1 < 0x2386f26fc10000);
        require(!arg1 < 0x016345785d8a0000);
        require(arg1 < 0x016345785d8a0000);
        require(!arg1 < 0x0de0b6b3a7640000);
        require(arg1 < 0x0de0b6b3a7640000);
        require(0x64);
        require(arg1 < 0x4563918244f40000);
        require(0x64);
        require(!(((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) + ((((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) * 0x012c) / 0x64)) < ((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000));
        require(!(((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) + ((((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) * 0x012c) / 0x64)) > unresolved_d8a54360);
        require(!bytes1(unresolved_c108d542 / 0x01));
        if (!(unresolved_efca2eed + (((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) + ((((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) * 0x012c) / 0x64))) < unresolved_efca2eed) {
            unresolved_efca2eed = unresolved_efca2eed + (((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) + ((((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) * 0x012c) / 0x64));
            if (!(((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) + ((((unresolved_d207b7aa * arg1) / 0x0de0b6b3a7640000) * 0x012c) / 0x64)) > unresolved_d8a54360) {
                if (0x64) {
                    if (arg1 < 0x0de0b6b3a7640000) {
                        if (0x64) {
                            if (arg1 < 0x4563918244f40000) {
                                if (0x64) {
                                    if (arg1 < 0x016345785d8a0000) {
                                    }
                                    if (0x64) {
                                        if (arg1 < 0x016345785d8a0000) {
                                            if (!arg1 < 0x0de0b6b3a7640000) {
                                                if (arg1 < 0x0de0b6b3a7640000) {
                                                    if (0x64) {
                                                        if (0x64) {
                                                            if (arg1 < 0x016345785d8a0000) {
                                                            }
                                                        }
                                                        if (arg1 < 0x2386f26fc10000) {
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
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!msg.data.length < 0x64);
        require(!(address(arg1)) == 0);
        address var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_b[var_a] + arg2) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x9b1cbccc
    /// @custom:signature   Unresolved_9b1cbccc() public returns (bool)
    function Unresolved_9b1cbccc() public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        require(!bytes1(unresolved_c108d542 / 0x01));
        unresolved_c108d542 = (0x01 * 0x01) | (uint248(unresolved_c108d542));
        emit Event_7f95d919();
        return 0x01;
    }
    
    /// @custom:selector    0x8a56f3ee
    /// @custom:signature   Unresolved_8a56f3ee(uint256 arg0, address arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8a56f3ee(uint256 arg0, address arg1) public view {
        require(address(msg.sender) == (address(store_a / 0x01)));
        address var_a = address(arg1);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(arg1);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xf9f92be4
    /// @custom:signature   Unresolved_f9f92be4(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f9f92be4(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0xc489744b
    /// @custom:signature   Unresolved_c489744b(address arg0, address arg1) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c489744b(address arg0, address arg1) public returns (uint256) {
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        (bool success, bytes memory ret0) = address(store_a / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x2195845f
    /// @custom:signature   Unresolved_2195845f(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2195845f(address arg0) public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(store_a / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        if (arg1 == 0) {
            var_a = address(arg0);
            if (storage_map_b[var_a] == 0) {
                return 0;
                var_a = address(arg0);
                storage_map_b[var_a] = arg1;
                emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        if (address(arg0) == 0) {
            store_a = (address(arg0) * 0x01) | (uint96(store_a));
        }
    }
}