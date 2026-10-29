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
    uint256 public unresolved_3197cbb6;
    string public unresolved_95d89b41;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_w;
    bytes32 store_o;
    address public unresolved_8da5cb5b;
    bytes32 store_p;
    bytes32 store_j;
    uint256 public unresolved_16f4d022;
    bytes32 store_v;
    string public unresolved_06fdde03;
    uint256 public unresolved_f97e17d9;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_24bb49d6;
    uint256 public unresolved_708ddf7b;
    bytes32 store_g;
    uint256 store_q;
    bytes32 store_s;
    bytes32 store_r;
    address public unresolved_41fbb050;
    address public unresolved_91cca3db;
    bool public unresolved_313ce567;
    bool public unresolved_64bd7013;
    
    event Event_938e6fcc();
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg1);
        require(block.timestamp < unresolved_3197cbb6);
        require(!(address(arg0)) == (address(this)));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(bytes1(unresolved_64bd7013 / 0x01));
        require(!unresolved_f97e17d9 == 0);
        require(0x0de0b6b3a7640000);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        unresolved_18160ddd = unresolved_18160ddd - arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg1 * unresolved_f97e17d9) / 0x0de0b6b3a7640000);
        return 0x01;
        require(0x2710);
        store_g = unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710);
        require(0x0de0b6b3a7640000);
        unresolved_f97e17d9 = (address(this).balance) - store_g;
        require(unresolved_18160ddd / 0x0de0b6b3a7640000);
        if (unresolved_64bd7013 / 0x01) {
            if (unresolved_64bd7013 / 0x01) {
                if (!unresolved_64bd7013 / 0x0100) {
                    unresolved_64bd7013 = (0x01 * 0x01) | (uint248(unresolved_64bd7013));
                    unresolved_64bd7013 = (0 * 0x0100) | (uint248(unresolved_64bd7013));
                    if (!unresolved_64bd7013 / 0x010000) {
                    }
                    if (!unresolved_64bd7013 / 0x010000) {
                        if (!unresolved_16f4d022 == 0x05) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x1ef3755d
    /// @custom:signature   Unresolved_1ef3755d() public
    function Unresolved_1ef3755d() public {
        require(!bytes1(unresolved_64bd7013 / 0x01));
        require(!block.timestamp < unresolved_3197cbb6);
        require(0x2710);
        unresolved_24bb49d6 = (address(this).balance * 0x07d0) / 0x2710;
        require(block.timestamp < unresolved_3197cbb6);
        require(0x2710);
        store_j = unresolved_708ddf7b;
        store_g = 0;
        unresolved_24bb49d6 = 0;
        require(!(unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) > 0);
        require(0x02);
        (bool success, bytes memory ret0) = address(unresolved_41fbb050 / 0x01).transfer((unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) / 0x02);
        require(0x04);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer((unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) / 0x04);
        require(0x04);
        (bool success, bytes memory ret0) = address(unresolved_91cca3db / 0x01).transfer((unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) / 0x04);
        unresolved_64bd7013 = (0 * 0x01) | (uint248(unresolved_64bd7013));
        unresolved_64bd7013 = (0 * 0x0100) | (uint248(unresolved_64bd7013));
        unresolved_64bd7013 = (0 * 0x010000) | (uint248(unresolved_64bd7013));
        unresolved_3197cbb6 = block.timestamp + 0x069780;
        store_o = unresolved_3197cbb6 + 0x015180;
        store_p = store_o + 0x015180;
        store_q = block.timestamp + 0x093a80;
        store_r = store_q + 0x069780;
        store_s = store_r + 0x015180;
        store_j = 0;
        unresolved_708ddf7b = 0;
        store_g = 0;
        unresolved_f97e17d9 = 0;
        unresolved_16f4d022 = 0;
        emit Event_938e6fcc(unresolved_3197cbb6, store_o, store_p);
        unresolved_64bd7013 = (0 * 0x01) | (uint248(unresolved_64bd7013));
        unresolved_64bd7013 = (0 * 0x0100) | (uint248(unresolved_64bd7013));
        unresolved_64bd7013 = (0 * 0x010000) | (uint248(unresolved_64bd7013));
        unresolved_3197cbb6 = block.timestamp + 0x069780;
        store_o = unresolved_3197cbb6 + 0x015180;
        store_p = store_o + 0x015180;
        store_q = block.timestamp + 0x093a80;
        store_r = store_q + 0x069780;
        store_s = store_r + 0x015180;
        store_j = 0;
        unresolved_708ddf7b = 0;
        store_g = 0;
        unresolved_f97e17d9 = 0;
        unresolved_16f4d022 = 0;
        emit Event_938e6fcc(unresolved_3197cbb6, store_o, store_p);
        if (unresolved_64bd7013 / 0x01) {
            if (unresolved_64bd7013 / 0x01) {
                require(bytes1(unresolved_64bd7013 / 0x01));
                unresolved_64bd7013 = (0x01 * 0x01) | (uint248(unresolved_64bd7013));
                unresolved_64bd7013 = (0 * 0x0100) | (uint248(unresolved_64bd7013));
                require(bytes1(unresolved_64bd7013 / 0x01));
            }
            require(!bytes1(unresolved_64bd7013 / 0x0100));
            require(!bytes1(unresolved_64bd7013 / 0x010000));
        }
        require(bytes1(unresolved_64bd7013 / 0x01));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        var_a = address(arg0);
        require(storage_map_b[var_a] < arg2);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        if (!storage_map_b[var_a] < 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) {
            emit Event_ddf252ad(address(arg0), address(arg1), arg2);
            return 0x01;
            var_a = address(msg.sender);
            storage_map_b[var_a] = storage_map_b[var_a] - arg2;
            emit Event_ddf252ad(address(arg0), address(arg1), arg2);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x62779e15
    /// @custom:signature   Unresolved_62779e15() public
    function Unresolved_62779e15() public {
        require(block.timestamp < unresolved_3197cbb6);
        require(0x2710);
        store_j = unresolved_708ddf7b;
        store_g = 0;
        unresolved_24bb49d6 = 0;
        require(!(unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) > 0);
        require(0x02);
        (bool success, bytes memory ret0) = address(unresolved_41fbb050 / 0x01).transfer((unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) / 0x02);
        require(0x04);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer((unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) / 0x04);
        require(0x04);
        (bool success, bytes memory ret0) = address(unresolved_91cca3db / 0x01).transfer((unresolved_24bb49d6 + (((unresolved_708ddf7b - store_j) * 0x0212) / 0x2710)) / 0x04);
        if (unresolved_64bd7013 / 0x01) {
            if (unresolved_64bd7013 / 0x01) {
                if (!unresolved_64bd7013 / 0x0100) {
                    unresolved_64bd7013 = (0x01 * 0x01) | (uint248(unresolved_64bd7013));
                    unresolved_64bd7013 = (0 * 0x0100) | (uint248(unresolved_64bd7013));
                    if (!unresolved_64bd7013 / 0x010000) {
                    }
                    if (!unresolved_64bd7013 / 0x010000) {
                        if (!unresolved_16f4d022 == 0x05) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x65a5f1cd
    /// @custom:signature   Unresolved_65a5f1cd(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_65a5f1cd(address arg0) public {
        require(address(msg.sender) == (address(unresolved_41fbb050 / 0x01)));
        unresolved_41fbb050 = (address(arg0) * 0x01) | (uint96(unresolved_41fbb050));
    }
    
    /// @custom:selector    0x88a8c95c
    /// @custom:signature   Unresolved_88a8c95c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_88a8c95c(address arg0) public {
        require(address(msg.sender) == (address(unresolved_91cca3db / 0x01)));
        unresolved_91cca3db = (address(arg0) * 0x01) | (uint96(unresolved_91cca3db));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf51fb6a1
    /// @custom:signature   Unresolved_f51fb6a1() public view returns (uint256)
    function Unresolved_f51fb6a1() public view returns (uint256) {
        if (!unresolved_16f4d022 == 0x05) {
            return 0;
            if (unresolved_16f4d022 < store_v) {
                var_b = 0x02;
                return (storage_map_w[var_b]) - unresolved_708ddf7b;
            }
        }
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
}