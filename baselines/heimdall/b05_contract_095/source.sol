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
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 public unresolved_2efb3f04;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 store_d;
    
    
    /// @custom:selector    0xd96a094a
    /// @custom:signature   Unresolved_d96a094a(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d96a094a(uint256 arg0) public payable {
        require(!address(msg.sender).code.length > 0);
        uint256 var_a = arg0;
        require(storage_map_a[var_a] > 0);
        var_a = arg0;
        require(!(address(storage_map_a[var_a])) == 0);
        var_a = arg0;
        require(msg.value == storage_map_a[var_a]);
        var_a = arg0;
        require(!(address(storage_map_a[var_a])) == (address(msg.sender)));
        var_a = arg0;
        storage_map_a[var_a] = (address(msg.sender)) | (uint96(storage_map_a[var_a]));
        var_a = arg0;
        require(storage_map_a[var_a]);
        require(storage_map_a[var_a]);
        require((0x7d * storage_map_a[var_a]) / storage_map_a[var_a] == 0x7d);
        require(0x64);
    }
    
    /// @custom:selector    0xb9186d7d
    /// @custom:signature   Unresolved_b9186d7d(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b9186d7d(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x13af4035
    /// @custom:signature   Unresolved_13af4035(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_13af4035(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x727cdf87
    /// @custom:signature   Unresolved_727cdf87(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_727cdf87(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(arg0 < 0);
        require(!arg0 < 0);
        store_d = arg0;
    }
    
    /// @custom:selector    0xff6477be
    /// @custom:signature   Unresolved_ff6477be(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ff6477be(uint256 arg0) public view returns (bytes memory) {
        uint256 var_c = arg0;
        var_a = var_a + ((0x20 * (((storage_map_e[var_c] & ((0x0100 * (!bytes1(storage_map_e[var_c]))) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) + 0x1f) / 0x20)) + 0x20);
        if (!(((0x0100 * (!storage_map_e[var_c])) - 0x01) & (storage_map_e[var_c])) / 0x02) {
            if (0x1f < (((0x0100 * (!storage_map_e[var_c])) - 0x01) & (storage_map_e[var_c]) / 0x02)) {
                var_c = keccak256(var_c);
                if ((0x20 + var_a) + (((0x0100 * (!storage_map_e[var_c])) - 0x01) & (storage_map_e[var_c]) / 0x02) > (0x20 + (0x20 + var_a))) {
                    if (!var_a.length) {
                        return abi.encodePacked(address(storage_map_e[var_c]), storage_map_e[var_c], 0x60, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_k));
                        return abi.encodePacked(address(storage_map_e[var_c]), storage_map_e[var_c], 0x60, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xe08503ec
    /// @custom:signature   Unresolved_e08503ec(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e08503ec(uint256 arg0) public pure returns (uint256) {
        if (arg0) {
            if (arg0) {
                if (((0x7d * arg0) / arg0) == 0x7d) {
                    if (0x64) {
                        return (0x7d * arg0) / 0x64;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x35f88860
    /// @custom:signature   Unresolved_35f88860(uint256 arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_35f88860(uint256 arg0, uint256 arg1, uint256 arg2) public {
        uint256 var_a = var_a + ((0x20 * ((arg1 + 0x1f) / 0x20)) + 0x20);
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(arg2 > 0);
        uint256 var_d = arg0;
        require(!storage_map_f[var_d]);
        var_d = arg0;
        require(!address(storage_map_f[var_d]));
        var_d = arg0;
        storage_map_f[var_d] = (address(unresolved_8da5cb5b)) | (uint96(storage_map_f[var_d]));
        storage_map_f[var_d] = arg2;
        storage_map_f[var_d] = arg2;
        var_d = keccak256(var_d);
        require(0x1f < var_a.length);
        storage_map_f[var_d] = 0x01 + (var_a.length + var_a.length);
        require(!var_a.length);
        require(!((0x20 + var_a) + var_a.length) > (0x20 + var_a));
        require(!(keccak256(var_d) + ((0x1f + (((0x0100 * (!bytes1(storage_map_f[var_d]))) - 0x01) & (storage_map_f[var_d]) / 0x02)) / 0x20)) > keccak256(var_d));
        unresolved_2efb3f04 = 0x01 + unresolved_2efb3f04;
        require(!unresolved_2efb3f04 > (0x01 + unresolved_2efb3f04));
        var_d = 0x01;
        storage_map_g[var_d] = arg0;
        var_d = 0x01;
        require(!(keccak256(var_d) + unresolved_2efb3f04) > ((0x01 + unresolved_2efb3f04) + keccak256(var_d)));
        var_d = 0x01;
        storage_map_g[var_d] = arg0;
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xea49ac03
    /// @custom:signature   Unresolved_ea49ac03() public view returns (bytes memory)
    function Unresolved_ea49ac03() public view returns (bytes memory) {
        var_a = var_a + (0x20 + (0x20 * unresolved_2efb3f04));
        if (!unresolved_2efb3f04) {
            var_d = 0x01;
            if ((0x20 + var_a) + (0x20 * unresolved_2efb3f04) > (0x20 + (0x20 + var_a))) {
                if (!0 < (0x20 * var_a.length)) {
                    return abi.encodePacked(0x20, var_a.length);
                }
            }
        }
    }
    
    /// @custom:selector    0x5ba9e48e
    /// @custom:signature   Unresolved_5ba9e48e(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_5ba9e48e(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        if (storage_map_a[var_a]) {
            if (storage_map_a[var_a]) {
                if ((0x7d * storage_map_a[var_a]) / storage_map_a[var_a] == 0x7d) {
                    if (0x64) {
                        return (0x7d * storage_map_a[var_a]) / 0x64;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xc41a360a
    /// @custom:signature   Unresolved_c41a360a(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c41a360a(uint256 arg0) public view returns (address) {
        uint256 var_a = arg0;
        return address(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xaf7520b9
    /// @custom:signature   Unresolved_af7520b9(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_af7520b9(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        return storage_map_a[var_a];
    }
}