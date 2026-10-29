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
    address public unresolved_9335dcb7;
    uint256 public unresolved_52d6804d;
    uint256 public unresolved_56d399e8;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_e25fe175;
    
    event Event_4cc4e2a1();
    event Event_8be0079c();
    
    /// @custom:selector    0xf088d547
    /// @custom:signature   Unresolved_f088d547(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f088d547(address arg0) public view {
        require(!msg.value < unresolved_52d6804d);
        if (address(arg0) == 0) {
            if (address(arg0) == (address(msg.sender))) {
                require(address(arg0) == 0);
                require(address(arg0) == (address(msg.sender)));
                var_a = address(msg.sender);
                require(storage_map_b[var_a] < unresolved_56d399e8);
                var_a = address(msg.sender);
                require(!storage_map_b[var_a] > 0);
                require(storage_map_b[var_a] > 0);
                require(!storage_map_b[var_a] > block.timestamp);
                var_a = address(msg.sender);
                require(0x3c);
                require(!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1);
                require(storage_map_b[var_a]);
                var_a = address(msg.sender);
                require((storage_map_b[var_a] * unresolved_e25fe175) / storage_map_b[var_a] == unresolved_e25fe175);
            }
        }
        var_a = address(msg.sender);
        if (!(storage_map_b[var_a] + msg.value) < storage_map_b[var_a]) {
            if (address(arg0) == (address(msg.sender))) {
            }
        }
    }
    
    /// @custom:selector    0xc71daccb
    /// @custom:signature   Unresolved_c71daccb() public view
    function Unresolved_c71daccb() public view {
        address var_a = address(msg.sender);
        if (!storage_map_b[var_a] > block.timestamp) {
            if (0x3c) {
                if (!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1) {
                    var_a = address(msg.sender);
                    if (!storage_map_b[var_a] == 0) {
                        if (storage_map_b[var_a]) {
                            if ((storage_map_b[var_a] * unresolved_e25fe175) / storage_map_b[var_a] == unresolved_e25fe175) {
                                var_a = address(msg.sender);
                                if (!storage_map_b[var_a] == 0) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6d435421
    /// @custom:signature   Unresolved_6d435421(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_6d435421(address arg0, address arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
        unresolved_9335dcb7 = (address(arg1) * 0x01) | (uint96(unresolved_9335dcb7));
    }
    
    /// @custom:selector    0x0c19f80e
    /// @custom:signature   Unresolved_0c19f80e(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0c19f80e(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x835c1154
    /// @custom:signature   Unresolved_835c1154(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_835c1154(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0xf2729d8a
    /// @custom:signature   Unresolved_f2729d8a(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2729d8a(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (!storage_map_b[var_a] > block.timestamp) {
            if (0x3c) {
                return (block.timestamp - storage_map_b[var_a]) / 0x3c;
            }
        }
    }
    
    /// @custom:selector    0x4484780b
    /// @custom:signature   Unresolved_4484780b(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4484780b(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x9d9fcc72
    /// @custom:signature   Unresolved_9d9fcc72(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9d9fcc72(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x943dfef1
    /// @custom:signature   Unresolved_943dfef1() public
    function Unresolved_943dfef1() public {
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] < unresolved_52d6804d);
        require(!(address(this).balance) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_b[var_a]);
        emit Event_4cc4e2a1(address(msg.sender), storage_map_b[var_a]);
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public view
    function Unresolved_3ccfd60b() public view {
        address var_a = address(msg.sender);
        if (storage_map_b[var_a] > 0) {
            var_a = address(msg.sender);
            if (!storage_map_b[var_a] > block.timestamp) {
                require(storage_map_b[var_a] > 0);
                require(!storage_map_b[var_a] > block.timestamp);
                var_a = address(msg.sender);
                require(0x3c);
                require(!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1);
                require(storage_map_b[var_a]);
                var_a = address(msg.sender);
                require((storage_map_b[var_a] * unresolved_e25fe175) / storage_map_b[var_a] == unresolved_e25fe175);
            }
        }
    }
    
    /// @custom:selector    0xf8b2cb4f
    /// @custom:signature   Unresolved_f8b2cb4f(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f8b2cb4f(address arg0) public view {
        address var_a = address(arg0);
        if (!storage_map_b[var_a] > block.timestamp) {
            if (0x3c) {
                if (!((block.timestamp - storage_map_b[var_a]) / 0x3c) < 0x10e1) {
                    var_a = address(arg0);
                    if (!storage_map_b[var_a] == 0) {
                        if (storage_map_b[var_a]) {
                            if ((storage_map_b[var_a] * unresolved_e25fe175) / storage_map_b[var_a] == unresolved_e25fe175) {
                                var_a = address(arg0);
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