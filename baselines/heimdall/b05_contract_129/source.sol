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
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_e;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_275e2d3f;
    bool public unresolved_fface4a3;
    mapping(bytes32 => bytes32) storage_map_h;
    mapping(bytes32 => bytes32) storage_map_i;
    mapping(bytes32 => bytes32) storage_map_d;
    mapping(bytes32 => bytes32) storage_map_f;
    bytes32 storage_map_j[unresolved_275e2d3f + 0x01];
    mapping(bytes32 => bytes32) storage_map_j;
    mapping(bytes32 => bytes32) storage_map_k;
    
    
    /// @custom:selector    0x7e33e361
    /// @custom:signature   Unresolved_7e33e361(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7e33e361(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_fface4a3 = arg0 | (uint248(unresolved_fface4a3));
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        address var_a = msg.sender;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = 0;
    }
    
    /// @custom:selector    0x9d3aee8d
    /// @custom:signature   Unresolved_9d3aee8d(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_9d3aee8d(uint256 arg0) public view returns (uint256) {
        if (arg0 < unresolved_275e2d3f) {
            uint256 var_a = 0;
            return storage_map_e[var_a];
        }
    }
    
    /// @custom:selector    0xae7385a5
    /// @custom:signature   Unresolved_ae7385a5(uint256 arg0, uint256 arg1) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_ae7385a5(uint256 arg0, uint256 arg1) public view returns (address) {
        if (arg0 < unresolved_275e2d3f) {
            uint256 var_a = 0;
            if (arg1 < (storage_map_e[var_a])) {
                var_a = keccak256(var_a) + arg0;
                return address(storage_map_f[var_a]);
            }
        }
    }
    
    /// @custom:selector    0xd3481bd0
    /// @custom:signature   Unresolved_d3481bd0(uint256 arg0, uint256 arg1) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d3481bd0(uint256 arg0, uint256 arg1) public payable {
        address var_a = msg.sender;
        storage_map_d[var_a] = msg.value + storage_map_d[var_a];
        var_a = msg.sender;
        require(!storage_map_d[var_a] < (0x11c37937e08000 * (0x02 ** arg1)));
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - (0x11c37937e08000 * (0x02 ** arg1));
        require(!arg0 == unresolved_275e2d3f);
        require(!arg0 > unresolved_275e2d3f);
        require(arg0 < unresolved_275e2d3f);
        var_a = 0;
        require(arg1 == (storage_map_e[var_a]));
        require(arg0 < unresolved_275e2d3f);
        var_a = 0;
        storage_map_g[var_a] = (storage_map_g[var_a]) + 0x01;
        var_a = arg0 + keccak256(var_a);
        storage_map_h[var_a] = msg.sender | (uint96(storage_map_h[var_a]));
        require(arg1);
        require(0x64);
        require(arg0 < unresolved_275e2d3f);
        var_a = 0;
        require((arg1 - 0x01) < (storage_map_e[var_a]));
        var_a = address(storage_map_i[arg1 - 0x01]);
        storage_map_d[var_a] = ((0x63 * (0x11c37937e08000 * (0x02 ** arg1))) / 0x64) + storage_map_d[var_a];
        require(0x64);
        var_a = address(unresolved_8da5cb5b);
        storage_map_d[var_a] = storage_map_d[var_a] + ((0x11c37937e08000 * (0x02 ** arg1)) / 0x64);
        var_a = address(unresolved_8da5cb5b);
        storage_map_d[var_a] = (0x11c37937e08000 * (0x02 ** arg1)) + storage_map_d[var_a];
        require(!bytes1(unresolved_fface4a3));
        unresolved_275e2d3f = unresolved_275e2d3f + 0x01;
        if (!unresolved_275e2d3f > (unresolved_275e2d3f + 0x01)) {
            require(!unresolved_275e2d3f > (unresolved_275e2d3f + 0x01));
            storage_map_j[unresolved_275e2d3f + 0x01] = 0;
            var_a = (unresolved_275e2d3f + 0x01) + keccak256(var_a);
            require(!(keccak256(var_a) + unresolved_275e2d3f) > ((unresolved_275e2d3f + 0x01) + keccak256(var_a)));
        }
        require(arg0 < unresolved_275e2d3f);
    }
    
    /// @custom:selector    0x26a49e37
    /// @custom:signature   Unresolved_26a49e37(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_26a49e37(uint256 arg0) public pure returns (uint256) {
        return 0x11c37937e08000 * (0x02 ** arg0);
    }
    
    /// @custom:selector    0xe3d670d7
    /// @custom:signature   Unresolved_e3d670d7(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e3d670d7(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
}