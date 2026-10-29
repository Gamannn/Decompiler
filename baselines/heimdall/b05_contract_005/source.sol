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
    uint256 public constant unresolved_2d28e89d = 1800;
    uint256 public constant unresolved_b74e825e = 100;
    uint256 public constant unresolved_f141d076 = 120;
    uint256 public constant unresolved_fd4c5c9f = 1000;
    uint256 public constant unresolved_3f6ea2a8 = 5;
    uint256 public constant unresolved_0a681f7f = 2;
    uint256 public constant unresolved_e338a490 = 100;
    uint256 public constant unresolved_11997dc6 = 5400;
    uint256 public constant unresolved_d90025d1 = 20;
    uint256 public constant unresolved_9af28b65 = 1;
    uint256 public constant unresolved_5ed75366 = 5;
    
    mapping(bytes32 => bytes32) storage_map_a;
    address public unresolved_40eedabb;
    uint256 public unresolved_c64fa2e4;
    uint256 public unresolved_29dcb0cf;
    uint256 public unresolved_1a06008a;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public unresolved_146ca531;
    uint256 public unresolved_4ba2363a;
    
    event Event_9722cdc6();
    event Event_0747ab2a();
    
    /// @custom:selector    0xfc9774c1
    /// @custom:signature   Unresolved_fc9774c1(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fc9774c1(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xb73c6ce9
    /// @custom:signature   Unresolved_b73c6ce9() public
    function Unresolved_b73c6ce9() public {
        require(!block.timestamp > unresolved_29dcb0cf);
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_c[var_a] > (address(this).balance));
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_c[var_a]);
        emit Event_9722cdc6(block.timestamp, address(msg.sender), storage_map_c[var_a]);
        if (!unresolved_4ba2363a == 0) {
            if (unresolved_4ba2363a) {
                if (((unresolved_4ba2363a * 0x01) / unresolved_4ba2363a) == 0x01) {
                    if (0x02) {
                        if (!((unresolved_4ba2363a * 0x01) / 0x02) > unresolved_4ba2363a) {
                            emit Event_0747ab2a(block.timestamp, address(unresolved_40eedabb / 0x01), unresolved_4ba2363a - ((unresolved_4ba2363a * 0x01) / 0x02), unresolved_29dcb0cf);
                            var_a = address(unresolved_40eedabb / 0x01);
                            if (!(storage_map_c[var_a] + (unresolved_4ba2363a - ((unresolved_4ba2363a * 0x01) / 0x02))) < storage_map_c[var_a]) {
                                var_a = address(unresolved_40eedabb / 0x01);
                                var_b = 0x01;
                                storage_map_c[var_a] = storage_map_c[var_a] + (unresolved_4ba2363a - ((unresolved_4ba2363a * 0x01) / 0x02));
                                unresolved_146ca531 = var_b + unresolved_146ca531;
                                unresolved_4ba2363a = (unresolved_4ba2363a * 0x01) / 0x02;
                                unresolved_40eedabb = (address(store_g / 0x01) * 0x01) | (uint96(unresolved_40eedabb));
                                if (0x0de0b6b3a7640000) {
                                    if (!0x78 == 0) {
                                        if (!0x0708 < 0x0708) {
                                            if (!0x0708 > 0x1518) {
                                                if (!0 > 0x1518) {
                                                    if (0x78) {
                                                        if (((0x78 * (unresolved_4ba2363a / 0x0de0b6b3a7640000)) / 0x78) == (unresolved_4ba2363a / 0x0de0b6b3a7640000)) {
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
    /// @custom:signature   Unresolved_2e92abdd() public
    function Unresolved_2e92abdd() public {
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_c[var_a] > unresolved_c64fa2e4);
        require(!unresolved_1a06008a == 0);
        require(unresolved_1a06008a);
        require(((unresolved_1a06008a * storage_map_c[var_a]) / unresolved_1a06008a) == storage_map_c[var_a]);
        require(unresolved_c64fa2e4);
        require(!((unresolved_1a06008a * storage_map_c[var_a]) / unresolved_c64fa2e4) > (address(this).balance));
        var_a = address(msg.sender);
        storage_map_c[var_a] = 0;
        require(!storage_map_c[var_a] > unresolved_c64fa2e4);
    }
    
    /// @custom:selector    0x1998aeef
    /// @custom:signature   Unresolved_1998aeef() public view
    function Unresolved_1998aeef() public view {
        if (!block.timestamp > unresolved_29dcb0cf) {
            if (!unresolved_4ba2363a == 0) {
                if (unresolved_4ba2363a) {
                    if (((unresolved_4ba2363a * 0x05) / unresolved_4ba2363a) == 0x05) {
                        if (0x03e8) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x543fd313
    /// @custom:signature   Unresolved_543fd313(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_543fd313(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
}