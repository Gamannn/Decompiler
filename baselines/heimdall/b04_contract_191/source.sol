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
    bytes32 store_j;
    address store_a;
    address store_h;
    bytes32 store_c;
    uint256 store_b;
    address store_e;
    bytes32 store_g;
    uint256 store_f;
    mapping(bytes32 => bytes32) storage_map_i;
    mapping(bytes32 => bytes32) storage_map_k;
    address store_d;
    
    event Event_e842aea7();
    event Event_786ac08e();
    
    /// @custom:selector    0x5de6f040
    /// @custom:signature   Unresolved_5de6f040(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_5de6f040(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        if (block.timestamp < store_b) {
            return 0;
            store_c = (arg0 * 0x01000000) | (uint248(store_c));
            return 0x01;
        }
    }
    
    /// @custom:selector    0x590efa59
    /// @custom:signature   Unresolved_590efa59(address arg0, address arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_590efa59(address arg0, address arg1) public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        store_d = (address(arg0) * 0x01) | (uint96(store_d));
        store_e = (address(arg1) * 0x01) | (uint96(store_e));
        return 0x01;
    }
    
    /// @custom:selector    0xc2783ee5
    /// @custom:signature   Unresolved_c2783ee5(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_c2783ee5(uint256 arg0, uint256 arg1) public returns (bool) {
        require(!arg0 == 0x01);
        require(!(bytes1(store_c / 0x010000)) == 0x01);
        require(store_b < block.timestamp);
        require(!block.timestamp > store_b);
        require(0x3c);
        uint256 var_a = 0;
        require(address(store_e / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_e / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_bd9a548b(var_c); // call
        require(!arg1 == 0);
        require(!arg1 == 0x01);
        return abi.encodePacked(store_f, store_g, store_h, (store_b - block.timestamp) / 0x3c, var_g.length, (bytes1(store_c / 0x01)));
        return abi.encodePacked(0, 0, 0, (store_b - block.timestamp) / 0x3c, 0, 0);
        require(0x0de0b6b3a7640000 > 0);
        require(0x0de0b6b3a7640000);
        require(0x0de0b6b3a7640000 > 0);
        require(0x0de0b6b3a7640000);
        require(0x0de0b6b3a7640000 > 0);
        require(0x0de0b6b3a7640000);
        return abi.encodePacked(store_f / 0x0de0b6b3a7640000, store_g / 0x0de0b6b3a7640000, store_h / 0x0de0b6b3a7640000, (store_b - block.timestamp) / 0x3c, var_g.length, (bytes1(store_c / 0x01)));
        return abi.encodePacked(0, 0, 0, 0, 0, 0);
    }
    
    /// @custom:selector    0x01b6b523
    /// @custom:signature   Unresolved_01b6b523(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_01b6b523(uint256 arg0) public view returns (uint256) {
        if (!arg0 == 0x01) {
            if (!(store_c / 0x010000) == 0x01) {
                address var_a = address(msg.sender);
                return storage_map_i[var_a];
                return 0;
            }
        }
    }
    
    /// @custom:selector    0x29c924cf
    /// @custom:signature   Unresolved_29c924cf(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_29c924cf(uint256 arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        if ((store_c / 0x0100000000) == 0) {
            if (!arg1 == 0x01) {
                store_f = arg0 * 0x0de0b6b3a7640000;
                store_c = (0x01 * 0x0100000000) | (uint248(store_c));
                return 0x01;
                return 0x01;
                if (!(store_c / 0x0100000000) == 0) {
                    return 0x01;
                    store_f = arg0 * 0x0de0b6b3a7640000;
                    store_c = (0x01 * 0x0100000000) | (uint248(store_c));
                    return 0x01;
                }
            }
        }
    }
    
    /// @custom:selector    0xb3e3d8b4
    /// @custom:signature   Unresolved_b3e3d8b4(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    function Unresolved_b3e3d8b4(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        if (!arg2 == 0x01) {
            store_b = block.timestamp + (arg3 * 0x3c);
            if (!arg0 == 0x01) {
                store_c = (arg1 * 0x010000) | (uint248(store_c));
                store_c = (0 * 0x0100) | (uint248(store_c));
                store_c = (0 * 0x01000000) | (uint248(store_c));
                if (!arg4 == 0x01) {
                    store_g = 0;
                    store_h = 0;
                    return 0x01;
                    return 0x01;
                }
            }
        }
    }
    
    /// @custom:selector    0x529db099
    /// @custom:signature   Unresolved_529db099(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_529db099(uint256 arg0) public view returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        if (!arg0 == 0x01) {
            return abi.encodePacked(!(!bytes1(store_c / 0x0100000000)), !(!bytes1(store_c / 0x010000)), !(!bytes1(store_c / 0x0100)), !(!bytes1(store_c / 0x01)), (bytes1(store_c / 0x01000000)));
            return abi.encodePacked(0, 0, 0, 0, 0);
        }
    }
    
    /// @custom:selector    0x01cb3b20
    /// @custom:signature   Unresolved_01cb3b20() public
    function Unresolved_01cb3b20() public {
        if (block.timestamp < store_b) {
            if (!(store_c / 0x010000) == 0x01) {
                if (store_g < store_f) {
                    if (!store_g < store_f) {
                        store_c = (0 * 0x01) | (uint248(store_c));
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x86578375
    /// @custom:signature   Unresolved_86578375(uint256 arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_86578375(uint256 arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(store_a / 0x01)));
        require(!bytes1(store_c / 0x01));
        require(!(address(store_j / 0x01)) == (address(msg.sender)));
        require(!(address(store_j / 0x01)) == (address(msg.sender)));
        return 0;
        require(!arg1 == 0x01);
        require(!store_h > store_g);
        require(!(address(this).balance) < (store_g - store_h));
        require(!(store_h + (store_g - store_h)) < store_h);
        store_h = store_h + (store_g - store_h);
        (bool success, bytes memory ret0) = address(store_j / 0x01).transfer(store_g - store_h);
        emit Event_786ac08e(address(store_j / 0x01), store_g - store_h);
        require(0x01 == 0x01);
        require(0x01 == 0x01);
        return 0x01;
        if (!store_c / 0x01) {
            if (!store_c / 0x01) {
                return 0;
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0xb4816be9
    /// @custom:signature   Unresolved_b4816be9(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b4816be9(uint256 arg0) public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        if (!(store_c / 0x010000000000) == 0x01) {
            if (!arg0 == 0x01) {
                selfdestruct(address(store_a / 0x01));
            }
        }
    }
    
    /// @custom:selector    0x0ed5410a
    /// @custom:signature   Unresolved_0ed5410a(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_0ed5410a(uint256 arg0) public view {
        require(address(msg.sender) == (address(store_a / 0x01)));
    }
    
    /// @custom:selector    0x9d3565ce
    /// @custom:signature   Unresolved_9d3565ce(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9d3565ce(address arg0) public {
        require(address(msg.sender) == (address(store_a / 0x01)));
        store_a = (address(arg0) * 0x01) | (uint96(store_a));
    }
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   Unresolved_fd6b7ef8() public
    function Unresolved_fd6b7ef8() public {
        require(block.timestamp < store_b);
        require(!bytes1(store_c / 0x01));
        require(!(bytes1(store_c / 0x01000000)) == 0x01);
        require(address(msg.sender) == (address(store_a / 0x01)));
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0;
        require(!storage_map_i[var_a] > 0);
        require(!(address(this).balance) < storage_map_i[var_a]);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_i[var_a]);
        var_a = address(msg.sender);
        storage_map_i[var_a] = storage_map_i[var_a];
        emit Event_e842aea7(address(msg.sender), storage_map_i[var_a], 0);
        require(!(store_h + storage_map_i[var_a]) < store_h);
        store_h = store_h + storage_map_i[var_a];
        if (store_c / 0x01) {
            if (store_c / 0x01) {
            }
        }
    }
}