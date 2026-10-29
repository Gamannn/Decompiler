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
    mapping(bytes32 => bytes32) storage_map_a;
    bool public unresolved_0c0ef2b0;
    uint256 public unresolved_71c8e333;
    address store_o;
    address public unresolved_35cd4cc4;
    address store_p;
    bytes32 store_j;
    address store_k;
    mapping(bytes32 => bytes32) storage_map_n;
    bool public unresolved_ca093888;
    address store_h;
    uint256 public unresolved_f759e298;
    uint256 public unresolved_44a3bb82;
    uint256 public unresolved_a1c4774b;
    address store_g;
    uint256 public unresolved_0f76c114;
    
    event Event_c60c9f06();
    event Event_884edad9();
    event Event_29157022();
    event Event_ee513927();
    
    /// @custom:selector    0x8d5ceeca
    /// @custom:signature   Unresolved_8d5ceeca(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8d5ceeca(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x52efea6e
    /// @custom:signature   Unresolved_52efea6e() public
    function Unresolved_52efea6e() public {
        require(!bytes1(unresolved_ca093888 / 0x01));
        require(unresolved_71c8e333 == 0);
        require(!unresolved_71c8e333 < block.number);
        (bool success, bytes memory ret0) = address(store_g / 0x01).transfer(address(this).balance);
        if (unresolved_71c8e333 == 0) {
        }
    }
    
    /// @custom:selector    0x64d6a95f
    /// @custom:signature   Unresolved_64d6a95f(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_64d6a95f(uint256 arg0, uint256 arg1) public {
        require(!(address(msg.sender)) == (address(store_h / 0x01)));
        require(address(msg.sender) == (address(store_h / 0x01)));
        unresolved_a1c4774b = arg0;
        unresolved_f759e298 = arg1;
    }
    
    /// @custom:selector    0x1efb17ee
    /// @custom:signature   Unresolved_1efb17ee(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1efb17ee(address arg0) public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        store_g = (address(arg0) * 0x01) | (uint96(store_g));
    }
    
    /// @custom:selector    0x16fef995
    /// @custom:signature   Unresolved_16fef995() public
    function Unresolved_16fef995() public {
        require(!(address(msg.sender)) == (address(store_h / 0x01)));
        require(address(msg.sender) == (address(store_h / 0x01)));
        unresolved_ca093888 = (0x01 * 0x01) | (uint248(unresolved_ca093888));
        unresolved_71c8e333 = block.number + 0x0186a0;
    }
    
    /// @custom:selector    0x77e7ff41
    /// @custom:signature   Unresolved_77e7ff41() public payable
    function Unresolved_77e7ff41() public payable {
        require(!bytes1(unresolved_ca093888 / 0x01));
        require(msg.value == unresolved_a1c4774b);
        if (!unresolved_0f76c114 > 0) {
            if (!unresolved_0c0ef2b0 < block.number) {
                store_j = store_j + 0x01;
                if (!store_j == 0x01) {
                    if (!store_j == 0x02) {
                        unresolved_0f76c114 = unresolved_0f76c114 + msg.value;
                        store_k = (address(msg.sender) * 0x01) | (uint96(store_k));
                        emit Event_c60c9f06(unresolved_44a3bb82, address(msg.sender), unresolved_0f76c114);
                        unresolved_35cd4cc4 = (address(msg.sender) * 0x01) | (uint96(unresolved_35cd4cc4));
                        unresolved_0c0ef2b0 = block.number + unresolved_f759e298;
                        emit Event_29157022(unresolved_44a3bb82, address(msg.sender), unresolved_0f76c114, unresolved_0c0ef2b0);
                        if (0x03e8) {
                            unresolved_0f76c114 = unresolved_0f76c114 + ((msg.value * 0x03b6) / 0x03e8);
                            if (0x03e8) {
                                address var_e = address(store_g / 0x01);
                                storage_map_n[var_e] = storage_map_n[var_e] + ((msg.value * 0x0a) / 0x03e8);
                                if (0x03e8) {
                                    var_e = address(store_o / 0x01);
                                    storage_map_n[var_e] = storage_map_n[var_e] + ((msg.value * 0x19) / 0x03e8);
                                    if (0x03e8) {
                                        var_e = address(store_k / 0x01);
                                        storage_map_n[var_e] = storage_map_n[var_e] + ((msg.value * 0x0f) / 0x03e8);
                                        unresolved_35cd4cc4 = (address(msg.sender) * 0x01) | (uint96(unresolved_35cd4cc4));
                                        unresolved_0c0ef2b0 = block.number + unresolved_f759e298;
                                        emit Event_29157022(unresolved_44a3bb82, address(msg.sender), unresolved_0f76c114, unresolved_0c0ef2b0);
                                        unresolved_0f76c114 = msg.value;
                                        store_o = (address(msg.sender) * 0x01) | (uint96(store_o));
                                        emit Event_ee513927(unresolved_44a3bb82, address(msg.sender), unresolved_0f76c114);
                                        unresolved_35cd4cc4 = (address(msg.sender) * 0x01) | (uint96(unresolved_35cd4cc4));
                                        unresolved_0c0ef2b0 = block.number + unresolved_f759e298;
                                        emit Event_29157022(unresolved_44a3bb82, address(msg.sender), unresolved_0f76c114, unresolved_0c0ef2b0);
                                        unresolved_0f76c114 = 0;
                                        var_e = address(unresolved_35cd4cc4 / 0x01);
                                        storage_map_n[var_e] = storage_map_n[var_e] + unresolved_0f76c114;
                                        if (!unresolved_0f76c114 > 0) {
                                        }
                                    }
                                    if (!unresolved_0f76c114 > 0) {
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6fd902e1
    /// @custom:signature   Unresolved_6fd902e1() public view returns (uint256)
    function Unresolved_6fd902e1() public view returns (uint256) {
        return block.number;
    }
    
    /// @custom:selector    0x3e214e96
    /// @custom:signature   Unresolved_3e214e96(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3e214e96(address arg0) public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        store_p = (address(arg0) * 0x01) | (uint96(store_p));
    }
    
    /// @custom:selector    0xcd18d5a4
    /// @custom:signature   Unresolved_cd18d5a4(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_cd18d5a4(address arg0) public payable {
        require(address(msg.sender) == (address(store_p / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(0x01);
        require(!msg.value > 0x01);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - 0x01);
    }
    
    /// @custom:selector    0xfb6d0e8f
    /// @custom:signature   Unresolved_fb6d0e8f(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fb6d0e8f(address arg0) public {
        address var_a = address(arg0);
        require(!storage_map_a[var_a] == 0);
        var_a = address(arg0);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_a[var_a]);
        emit Event_884edad9(address(arg0), storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xfc06d2a6
    /// @custom:signature   Unresolved_fc06d2a6() public
    function Unresolved_fc06d2a6() public {
        require(!(address(msg.sender)) == (address(store_h / 0x01)));
        require(address(msg.sender) == (address(store_h / 0x01)));
        unresolved_ca093888 = (0 * 0x01) | (uint248(unresolved_ca093888));
        unresolved_71c8e333 = 0;
    }
    
    /// @custom:selector    0x8d086da4
    /// @custom:signature   Unresolved_8d086da4() public
    function Unresolved_8d086da4() public {
        require(!unresolved_0f76c114 > 0);
        require(!unresolved_0c0ef2b0 < block.number);
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
        emit Event_884edad9(address(msg.sender), storage_map_a[var_a]);
        unresolved_0f76c114 = 0;
        var_a = address(unresolved_35cd4cc4 / 0x01);
        storage_map_a[var_a] = storage_map_a[var_a] + unresolved_0f76c114;
        if (!unresolved_0f76c114 > 0) {
        }
        if (!unresolved_0f76c114 > 0) {
        }
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(address(msg.sender) == (address(store_h / 0x01)));
        store_h = (address(arg0) * 0x01) | (uint96(store_h));
    }
}