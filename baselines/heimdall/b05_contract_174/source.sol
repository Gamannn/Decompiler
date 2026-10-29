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
    uint256 public constant unresolved_2e029c65 = 70000000000000000000000000;
    uint256 public constant unresolved_b2e752cb = 5000000000000000000000000;
    uint256 public constant unresolved_40111f6d = 20000000000000000000000000;
    uint256 public constant unresolved_0c0078e8 = 10000000000000000000000000;
    uint256 public constant unresolved_923f8455 = 1800;
    uint256 public constant unresolved_76636e73 = 20;
    uint256 public constant unresolved_3a752c31 = 10000000000000000000000000;
    
    uint256 public unresolved_49e627d2;
    mapping(bytes32 => bytes32) storage_map_s;
    bool public unresolved_f9e8ad7c;
    uint256 public unresolved_94169f25;
    uint256 public unresolved_133af8b3;
    uint256 public unresolved_dd9546b1;
    uint256 public unresolved_33c9b83c;
    mapping(bytes32 => bytes32) storage_map_m;
    uint256 public unresolved_a7c3d71b;
    uint256 public unresolved_2ecc8703;
    bool public unresolved_afec91c4;
    address public unresolved_93e59dc1;
    uint256 public unresolved_90ce9e5b;
    uint256 public unresolved_3c6a71f7;
    address public unresolved_fc0c546a;
    mapping(bytes32 => bytes32) storage_map_a;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_ab;
    uint256 public unresolved_930cd62e;
    uint256 public unresolved_5e58217d;
    bytes32 store_o;
    uint256 public unresolved_43d42780;
    bool public unresolved_a993772f;
    uint256 public unresolved_09b258f7;
    uint256 public unresolved_a2d435d4;
    uint256 public unresolved_3fa615b0;
    bool public unresolved_fcc9b48c;
    uint256 public unresolved_5fcc9d0f;
    address public unresolved_aecd15e3;
    uint256 public unresolved_0add0baa;
    
    event Event_6985a022();
    event Event_8be0079c();
    event Event_7805862f();
    
    /// @custom:selector    0xd758d944
    /// @custom:signature   Unresolved_d758d944(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d758d944(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x57e71cd7
    /// @custom:signature   Unresolved_57e71cd7(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_57e71cd7(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(bytes1(unresolved_fc0c546a));
        require(block.timestamp < unresolved_a993772f);
        require(!arg0 > unresolved_5e58217d);
        unresolved_5fcc9d0f = arg0;
    }
    
    /// @custom:selector    0x590e1ae3
    /// @custom:signature   Unresolved_590e1ae3() public view
    function Unresolved_590e1ae3() public view {
        require(!bytes1(unresolved_afec91c4));
        require(!block.timestamp > unresolved_fcc9b48c);
        require(!block.timestamp > unresolved_fcc9b48c);
        require(block.timestamp > unresolved_fcc9b48c);
        address var_a = address(msg.sender);
        require(!(storage_map_m[var_a] + storage_map_m[var_a]) < storage_map_m[var_a]);
        require(!(unresolved_2ecc8703 + unresolved_fcc9b48c) < unresolved_fcc9b48c);
        require(!block.timestamp > (unresolved_2ecc8703 + unresolved_fcc9b48c));
        if (!(unresolved_33c9b83c + unresolved_43d42780) < unresolved_43d42780) {
            if (!(unresolved_33c9b83c + unresolved_43d42780) < unresolved_3fa615b0) {
            }
            if (!unresolved_afec91c4) {
            }
        }
    }
    
    /// @custom:selector    0x940bb344
    /// @custom:signature   Unresolved_940bb344() public
    function Unresolved_940bb344() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(unresolved_afec91c4));
        require(block.timestamp > unresolved_fcc9b48c);
        require(address(unresolved_fc0c546a / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x0100).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_98d5a1b1(var_b); // call
        store_o = 0x01 | (uint248(store_o));
        require(bytes1(unresolved_afec91c4));
    }
    
    /// @custom:selector    0x3a0046a3
    /// @custom:signature   Unresolved_3a0046a3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_3a0046a3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x75796f76
    /// @custom:signature   Unresolved_75796f76(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_75796f76(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        unresolved_aecd15e3 = (address(arg0)) | (uint96(unresolved_aecd15e3));
    }
    
    /// @custom:selector    0x1ee7ccc7
    /// @custom:signature   Unresolved_1ee7ccc7(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_1ee7ccc7(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_90ce9e5b) {
            var_a = 0x0d;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0x077d256a
    /// @custom:signature   Unresolved_077d256a(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_077d256a(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_930cd62e) {
            var_a = 0x0f;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0x210a854b
    /// @custom:signature   Unresolved_210a854b(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_210a854b(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_49e627d2) {
            var_a = 0x13;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0xb92ddee6
    /// @custom:signature   Unresolved_b92ddee6(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_b92ddee6(uint256 arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(arg0 < block.timestamp);
        require(!arg1 > arg0);
        require(arg0 > unresolved_a993772f);
        unresolved_a7c3d71b = arg0;
        unresolved_fcc9b48c = arg1;
        unresolved_afec91c4 = 0x01 | (uint248(unresolved_afec91c4));
    }
    
    /// @custom:selector    0x77c34ee7
    /// @custom:signature   Unresolved_77c34ee7() public view returns (uint256)
    function Unresolved_77c34ee7() public view returns (uint256) {
        if (!store_o) {
            return 0;
            if (!block.timestamp > unresolved_a993772f) {
                if (!unresolved_5fcc9d0f > unresolved_5e58217d) {
                }
            }
        }
    }
    
    /// @custom:selector    0xab2a5772
    /// @custom:signature   Unresolved_ab2a5772(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ab2a5772(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(bytes1(unresolved_fc0c546a));
        require(block.timestamp < unresolved_a993772f);
        require(arg0 > unresolved_5fcc9d0f);
        unresolved_5e58217d = arg0;
    }
    
    /// @custom:selector    0xfe2d8933
    /// @custom:signature   Unresolved_fe2d8933(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fe2d8933(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x9904e174
    /// @custom:signature   Unresolved_9904e174() public payable
    function Unresolved_9904e174() public payable {
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        require(address(unresolved_93e59dc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_93e59dc1 / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_3af32abf(var_c, var_d); // call
        require(var_e.length);
        require(!bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        require(!address(msg.sender));
        require(!msg.value < unresolved_dd9546b1);
        require(!block.timestamp > unresolved_f9e8ad7c);
        require(!bytes1(unresolved_afec91c4));
        require(!block.timestamp > unresolved_a7c3d71b);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_a7c3d71b);
        require(!block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(!block.timestamp > unresolved_a7c3d71b);
        require(block.timestamp > unresolved_a7c3d71b);
        if (block.timestamp > unresolved_f9e8ad7c) {
            address var_f = address(msg.sender);
            if (!(msg.value + storage_map_ab[var_f]) < storage_map_ab[var_f]) {
                if (!(msg.value + storage_map_ab[var_f]) > unresolved_0add0baa) {
                    require(!(msg.value + storage_map_ab[var_f]) < storage_map_ab[var_f]);
                    require(!(msg.value + storage_map_ab[var_f]) > unresolved_0add0baa);
                    require(!storage_map_ab[var_f] > unresolved_0add0baa);
                    require(!(unresolved_0add0baa - storage_map_ab[var_f]) > msg.value);
                    require(block.timestamp > unresolved_f9e8ad7c);
                    require(msg.value);
                    require(msg.value);
                    require(((unresolved_09b258f7 * msg.value) / msg.value) == unresolved_09b258f7);
                    require(block.timestamp > unresolved_f9e8ad7c);
                }
                require(!bytes1(store_o));
                require(block.timestamp > unresolved_f9e8ad7c);
                require(!unresolved_5fcc9d0f > unresolved_5e58217d);
            }
        }
        require(msg.value);
        require(msg.value);
        require(!bytes1(store_o));
        require(0 > 0);
        if (!block.timestamp > unresolved_a993772f) {
            if (!unresolved_5fcc9d0f > unresolved_5e58217d) {
                require(!block.timestamp > unresolved_a993772f);
                require(!unresolved_5fcc9d0f > unresolved_5e58217d);
            }
            require(!block.timestamp > unresolved_a993772f);
            require(block.timestamp < unresolved_fcc9b48c);
            require(!block.timestamp > unresolved_f9e8ad7c);
            require(block.timestamp > unresolved_f9e8ad7c);
            require(!block.timestamp < unresolved_fcc9b48c);
            require(!bytes1(store_o));
            require(0 > 0);
            require(block.timestamp > unresolved_f9e8ad7c);
        }
        if (!block.timestamp > unresolved_a993772f) {
        }
        require(block.timestamp > unresolved_f9e8ad7c);
        if (!block.timestamp > unresolved_a993772f) {
            require(!block.timestamp > unresolved_a993772f);
        }
        require(block.timestamp > unresolved_f9e8ad7c);
        require(!bytes1(unresolved_afec91c4));
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(!block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        if (!block.timestamp > unresolved_a993772f) {
            if (0 > 0) {
            }
            if (!unresolved_afec91c4) {
                if (!block.timestamp > unresolved_a7c3d71b) {
                    require(!block.timestamp > unresolved_a993772f);
                }
                require(!bytes1(unresolved_afec91c4));
            }
            require(!block.timestamp > unresolved_a7c3d71b);
            require(!bytes1(unresolved_afec91c4));
        }
        require(address(msg.sender));
    }
    
    /// @custom:selector    0xae3b748d
    /// @custom:signature   Unresolved_ae3b748d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ae3b748d(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(bytes1(unresolved_fc0c546a));
        require(block.timestamp < unresolved_a993772f);
        unresolved_3fa615b0 = arg0;
    }
    
    /// @custom:selector    0xc8997121
    /// @custom:signature   Unresolved_c8997121(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c8997121(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(unresolved_afec91c4));
        require(!block.timestamp > unresolved_fcc9b48c);
        require(block.timestamp > unresolved_fcc9b48c);
        require(!bytes1(unresolved_afec91c4));
        require(!block.timestamp > unresolved_fcc9b48c);
        require(!block.timestamp > unresolved_fcc9b48c);
        require(block.timestamp > unresolved_fcc9b48c);
        (bool success, bytes memory ret0) = address(unresolved_aecd15e3).transfer(arg0);
        require(!(unresolved_2ecc8703 + unresolved_fcc9b48c) < unresolved_fcc9b48c);
        require(!(unresolved_33c9b83c + unresolved_43d42780) < unresolved_43d42780);
        require(!(unresolved_33c9b83c + unresolved_43d42780) < unresolved_3fa615b0);
        require((unresolved_33c9b83c + unresolved_43d42780) < unresolved_3fa615b0);
        if (!unresolved_afec91c4) {
        }
        if (!(unresolved_33c9b83c + unresolved_43d42780) < unresolved_43d42780) {
            if (!unresolved_afec91c4) {
                if (unresolved_afec91c4) {
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   Unresolved_8456cb59() public
    function Unresolved_8456cb59() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        unresolved_8da5cb5b = 0x010000000000000000000000000000000000000000 | (uint248(unresolved_8da5cb5b));
        emit Event_6985a022();
    }
    
    /// @custom:selector    0x0edfe7ec
    /// @custom:signature   Unresolved_0edfe7ec(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0edfe7ec(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        unresolved_afec91c4 = (uint96(unresolved_afec91c4)) | (0x0100 * (address(arg0)));
    }
    
    /// @custom:selector    0x9a956915
    /// @custom:signature   Unresolved_9a956915(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9a956915(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x1dfa3ca8
    /// @custom:signature   Unresolved_1dfa3ca8(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_1dfa3ca8(address arg0, uint256 arg1) public {
        uint256 var_a = 0;
        address var_c = address(arg0);
        require(address(unresolved_93e59dc1).code.length);
        (bool success, bytes memory ret0) = address(unresolved_93e59dc1).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_3af32abf(var_c, var_d); // call
        require(var_e.length);
        require(!bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        require(address(unresolved_afec91c4 / 0x0100) == (address(msg.sender)));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!address(arg0));
        require(arg1 > 0);
        require(!block.timestamp > unresolved_f9e8ad7c);
        require(!bytes1(unresolved_afec91c4));
        require(!block.timestamp > unresolved_a7c3d71b);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_a7c3d71b);
        require(!block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(!block.timestamp > unresolved_a7c3d71b);
        require(block.timestamp > unresolved_a7c3d71b);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        address var_f = address(arg0);
        require(!(arg1 + storage_map_ab[var_f]) < storage_map_ab[var_f]);
        require(unresolved_0add0baa);
        require(unresolved_0add0baa);
        require(((unresolved_09b258f7 * unresolved_0add0baa) / unresolved_0add0baa) == unresolved_09b258f7);
        require(!(unresolved_09b258f7 * unresolved_0add0baa) < (arg1 + storage_map_ab[var_f]));
        require(block.timestamp > unresolved_f9e8ad7c);
        var_f = address(arg0);
        require(!(arg1 + storage_map_ab[var_f]) < storage_map_ab[var_f]);
        require(!bytes1(store_o));
        require(0 > 0);
        if (!block.timestamp > unresolved_a993772f) {
            if (!unresolved_5fcc9d0f > unresolved_5e58217d) {
                if (!block.timestamp > unresolved_a993772f) {
                    if (0 > 0) {
                    }
                    require(!block.timestamp > unresolved_a993772f);
                    require(!unresolved_5fcc9d0f > unresolved_5e58217d);
                    require(!block.timestamp > unresolved_a993772f);
                    require(block.timestamp < unresolved_fcc9b48c);
                    require(!block.timestamp > unresolved_f9e8ad7c);
                    require(!block.timestamp < unresolved_fcc9b48c);
                    require(!bytes1(store_o));
                    require(0 > 0);
                    require(block.timestamp > unresolved_f9e8ad7c);
                }
                require(block.timestamp > unresolved_f9e8ad7c);
            }
        }
        if (!block.timestamp > unresolved_a993772f) {
        }
        require(block.timestamp > unresolved_f9e8ad7c);
        if (!block.timestamp > unresolved_a993772f) {
            require(!block.timestamp > unresolved_a993772f);
        }
        require(block.timestamp > unresolved_f9e8ad7c);
        require(!bytes1(unresolved_afec91c4));
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(!block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        require(block.timestamp > unresolved_f9e8ad7c);
        if (!block.timestamp > unresolved_a993772f) {
            if (0 > 0) {
            }
            if (!unresolved_afec91c4) {
                if (!block.timestamp > unresolved_a7c3d71b) {
                    require(!block.timestamp > unresolved_a993772f);
                }
                require(!bytes1(unresolved_afec91c4));
            }
            require(!block.timestamp > unresolved_a7c3d71b);
            require(!bytes1(unresolved_afec91c4));
        }
    }
    
    /// @custom:selector    0x7f4dd7a5
    /// @custom:signature   Unresolved_7f4dd7a5(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7f4dd7a5(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_133af8b3) {
            var_a = 0x15;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   Unresolved_3f4ba83a() public
    function Unresolved_3f4ba83a() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(bytes1(unresolved_8da5cb5b / 0x010000000000000000000000000000000000000000));
        unresolved_8da5cb5b = uint248(unresolved_8da5cb5b);
        emit Event_7805862f();
    }
}