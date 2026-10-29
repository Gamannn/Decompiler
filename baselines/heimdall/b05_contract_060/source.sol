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
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_r;
    uint256 public unresolved_3a68588a;
    uint256 public unresolved_e9e74835;
    bytes32 store_o;
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_n;
    uint256 public unresolved_472b8a6a;
    uint256 public unresolved_f222d0b9;
    uint256 public unresolved_68b6d55d;
    uint256 store_h;
    bytes32 store_i;
    bytes32 store_q;
    bytes32 store_l;
    mapping(bytes32 => bytes32) storage_map_m;
    mapping(bytes32 => bytes32) storage_map_k;
    bool public unresolved_b1385177;
    
    event Event_6fec4344();
    event Event_4b9c4358();
    event Event_19725c15();
    event Event_0ea4b14a();
    event Event_d2d225d6();
    event Event_ca1217f4();
    event Event_754bbc6c();
    event Event_e2df9c54();
    event Event_0abb3505();
    event Event_7c57b52c();
    
    /// @custom:selector    0xc63db22f
    /// @custom:signature   Unresolved_c63db22f() public view returns (bytes memory)
    function Unresolved_c63db22f() public view returns (bytes memory) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        if (!unresolved_f222d0b9) {
            var_d = 0x03;
            if ((0x20 + (0x20 + var_b)) + (0x20 * unresolved_f222d0b9) > (0x20 + (0x20 + (0x20 + var_b)))) {
                emit Event_0abb3505((0x20 + var_b) - var_b, unresolved_f222d0b9);
                uint256 var_b = var_b + (0x20 + (0x20 * unresolved_f222d0b9));
                if (!unresolved_f222d0b9) {
                    var_d = 0x03;
                    if ((0x20 + var_b) + (0x20 * unresolved_f222d0b9) > (0x20 + (0x20 + var_b))) {
                        if (!0 < (0x20 * var_b.length)) {
                            return abi.encodePacked((0x20 + var_b) - var_b, var_b.length);
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x542ee1e9
    /// @custom:signature   Unresolved_542ee1e9(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_542ee1e9(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_472b8a6a = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0xf8d2971f
    /// @custom:signature   Unresolved_f8d2971f(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f8d2971f(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_3a68588a = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0xf90f4560
    /// @custom:signature   Unresolved_f90f4560() public payable returns (bool)
    function Unresolved_f90f4560() public payable returns (bool) {
        require(!(bytes1(unresolved_b1385177 / 0x010000)) == 0x01);
        emit Event_7c57b52c(address(msg.sender), msg.value, block.number);
        require(!(bytes1(unresolved_b1385177 / 0x0100)) == 0x01);
        require(unresolved_f222d0b9 < unresolved_472b8a6a);
        emit Event_ca1217f4(0);
        return 0x01;
        require(!unresolved_f222d0b9 < unresolved_472b8a6a);
        store_h = block.number;
        uint256 var_d = 0x20 + (0x20 + (0x20 + var_d));
        require(var_d.length < 0x20);
        require(unresolved_f222d0b9);
        require(((keccak256(var_g) / 0x01) % unresolved_f222d0b9) < unresolved_f222d0b9);
        var_h = 0x03;
        require(0x64);
        require(0x64);
        require(!(bytes1(store_j / 0x01)) == 0x01);
        emit Event_19725c15((keccak256(var_g) / 0x01) % unresolved_f222d0b9, address(storage_map_m[var_h] / 0x01), store_h, (unresolved_68b6d55d * store_l) / 0x64);
        address var_h = address(storage_map_k[var_h] / 0x01);
        storage_map_n[var_h] = (unresolved_68b6d55d * store_l) / 0x64;
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer((unresolved_68b6d55d * store_o) / 0x64);
        emit Event_754bbc6c(address(unresolved_8da5cb5b / 0x01), (unresolved_68b6d55d * store_o) / 0x64);
        if (!(unresolved_b1385177 / 0x01) == 0x01) {
            var_h = address(storage_map_k[var_h] / 0x01);
            storage_map_n[var_h] = 0;
            (bool success, bytes memory ret0) = address(storage_map_k[var_h] / 0x01).transfer((unresolved_68b6d55d * store_l) / 0x64);
            var_h = address(storage_map_k[var_h] / 0x01);
            storage_map_n[var_h] = (unresolved_68b6d55d * store_l) / 0x64;
            emit Event_d2d225d6(address(storage_map_k[var_h] / 0x01), (unresolved_68b6d55d * store_l) / 0x64);
            store_i = 0;
            unresolved_f222d0b9 = 0;
            var_h = 0x03;
            if (!(keccak256(var_h) + unresolved_f222d0b9) > keccak256(var_h)) {
                unresolved_68b6d55d = 0;
                emit Event_0ea4b14a(0x01);
                unresolved_e9e74835 = unresolved_e9e74835 + store_q;
                return 0x01;
                emit Event_19725c15((keccak256(var_g) / 0x01) % unresolved_f222d0b9, address(storage_map_m[var_h] / 0x01), store_h, unresolved_68b6d55d);
                var_h = address(storage_map_k[var_h] / 0x01);
                storage_map_n[var_h] = unresolved_68b6d55d;
                if (!(unresolved_b1385177 / 0x01) == 0x01) {
                    var_h = address(storage_map_k[var_h] / 0x01);
                    storage_map_n[var_h] = 0;
                    (bool success, bytes memory ret0) = address(storage_map_k[var_h] / 0x01).transfer(unresolved_68b6d55d);
                    return 0x01;
                    emit Event_e2df9c54(address(msg.sender), msg.value);
                    if (!msg.value < unresolved_3a68588a) {
                        var_d = 0x20 + (0x20 + (0x20 + var_d));
                        if (var_d.length < 0x20) {
                            store_i = uint256(keccak256(var_g));
                            emit Event_4b9c4358(address(msg.sender), msg.value, block.number);
                            store_h = block.number;
                            unresolved_f222d0b9 = unresolved_f222d0b9 + 0x01;
                            var_h = 0x03;
                            storage_map_r[var_h] = (address(msg.sender) * 0x01) | (uint96(storage_map_r[var_h]));
                            emit Event_6fec4344(address(msg.sender), msg.value, block.number);
                            unresolved_68b6d55d = unresolved_68b6d55d + msg.value;
                            if (!(unresolved_b1385177 / 0x0100) == 0x01) {
                                if (unresolved_f222d0b9 < unresolved_472b8a6a) {
                                    emit Event_ca1217f4(0);
                                    return 0x01;
                                    if (!unresolved_f222d0b9 < unresolved_472b8a6a) {
                                        return 0x01;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4a8e9170
    /// @custom:signature   Unresolved_4a8e9170() public
    function Unresolved_4a8e9170() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(unresolved_68b6d55d);
        selfdestruct(address(unresolved_8da5cb5b / 0x01));
    }
}