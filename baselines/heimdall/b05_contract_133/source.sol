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
    mapping(bytes32 => bytes32) storage_map_b;
    mapping(bytes32 => bytes32) storage_map_a;
    
    
    /// @custom:selector    0xbefc3e2b
    /// @custom:signature   Unresolved_befc3e2b() public view returns (uint256)
    function Unresolved_befc3e2b() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xc600e1dc
    /// @custom:signature   Unresolved_c600e1dc(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c600e1dc(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        if (!storage_map_a[var_a] > block.timestamp) {
            var_a = address(arg0);
            if (block.timestamp - storage_map_a[var_a]) {
                if (0x278d00) {
                    return 0;
                    if (block.timestamp - storage_map_a[var_a]) {
                        if (storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / (block.timestamp - storage_map_a[var_a]) == storage_map_a[var_a]) {
                            if (0x278d00) {
                                return (storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a])) / 0x278d00;
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xd86479df
    /// @custom:signature   Unresolved_d86479df(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d86479df(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x1054d657
    /// @custom:signature   Unresolved_1054d657() public view
    function Unresolved_1054d657() public view {
        address var_a = address(msg.sender);
        if (!storage_map_a[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (block.timestamp - storage_map_a[var_a]) {
                if (0x278d00) {
                    if (block.timestamp - storage_map_a[var_a]) {
                        if (storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / (block.timestamp - storage_map_a[var_a]) == storage_map_a[var_a]) {
                            if (0x278d00) {
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xe3b61135
    /// @custom:signature   Unresolved_e3b61135() public
    function Unresolved_e3b61135() public {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        var_a = address(msg.sender);
        require(block.timestamp - storage_map_a[var_a]);
        require(block.timestamp - storage_map_a[var_a]);
        require(storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / (block.timestamp - storage_map_a[var_a]) == storage_map_a[var_a]);
        require(0x278d00);
        require((storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / 0x278d00) > 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = block.timestamp;
        require(!((storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / 0x278d00) + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = (storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / 0x278d00) + storage_map_a[var_a];
    }
    
    /// @custom:selector    0x43c6e10d
    /// @custom:signature   Unresolved_43c6e10d() public view returns (uint256)
    function Unresolved_43c6e10d() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xf09dd7c6
    /// @custom:signature   Unresolved_f09dd7c6() public
    function Unresolved_f09dd7c6() public {
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] > 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   Unresolved_12065fe0() public view returns (uint256)
    function Unresolved_12065fe0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] > block.timestamp);
        var_a = address(msg.sender);
        require(block.timestamp - storage_map_a[var_a]);
        require(block.timestamp - storage_map_a[var_a]);
        require(storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / (block.timestamp - storage_map_a[var_a]) == storage_map_a[var_a]);
        require(0x278d00);
        require((storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / 0x278d00) > 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = block.timestamp;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / 0x278d00);
    }
    
    /// @custom:selector    0x5c5f0265
    /// @custom:signature   Unresolved_5c5f0265(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_5c5f0265(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x7be00510
    /// @custom:signature   Unresolved_7be00510(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7be00510(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x5f3619b1
    /// @custom:signature   Unresolved_5f3619b1() public view returns (uint256)
    function Unresolved_5f3619b1() public view returns (uint256) {
        address var_a = address(msg.sender);
        if (!storage_map_a[var_a] > block.timestamp) {
            var_a = address(msg.sender);
            if (block.timestamp - storage_map_a[var_a]) {
                if (block.timestamp - storage_map_a[var_a]) {
                    if (storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / (block.timestamp - storage_map_a[var_a]) == storage_map_a[var_a]) {
                        if (0x278d00) {
                            return (storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a])) / 0x278d00;
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x7a99ba4f
    /// @custom:signature   Unresolved_7a99ba4f(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_7a99ba4f(address arg0) public view {
        if (!msg.value < 0x2386f26fc10000) {
            require(!msg.value < 0x2386f26fc10000);
            var_a = address(msg.sender);
            require(!storage_map_a[var_a] > block.timestamp);
            require(block.timestamp - storage_map_a[var_a]);
            require(block.timestamp - storage_map_a[var_a]);
            require(storage_map_a[var_a] * (block.timestamp - storage_map_a[var_a]) / (block.timestamp - storage_map_a[var_a]) == storage_map_a[var_a]);
            require(0x278d00);
        }
    }
}