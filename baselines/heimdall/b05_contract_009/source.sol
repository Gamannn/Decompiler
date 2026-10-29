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
    uint256 store_a;
    address public unresolved_481c6a75;
    mapping(bytes32 => bytes32) storage_map_b;
    address public unresolved_dfbf53ae;
    address store_d;
    
    event Event_69ca02dd();
    
    /// @custom:selector    0xf71d96cb
    /// @custom:signature   Unresolved_f71d96cb(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f71d96cb(uint256 arg0) public view returns (address) {
        if (arg0 < store_a) {
            var_a = 0x01;
            return address(storage_map_b[var_a]);
        }
    }
    
    /// @custom:selector    0xe97dcb62
    /// @custom:signature   Unresolved_e97dcb62() public payable
    function Unresolved_e97dcb62() public payable {
        require(msg.value > 0x2386f26fc10000);
        store_a = 0x01 + store_a;
        store_d = (address(msg.sender)) | (uint96(store_d));
    }
    
    /// @custom:selector    0x6f9fb98a
    /// @custom:signature   Unresolved_6f9fb98a() public view returns (uint256)
    function Unresolved_6f9fb98a() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x8b5b9ccc
    /// @custom:signature   Unresolved_8b5b9ccc() public view returns (bytes memory)
    function Unresolved_8b5b9ccc() public view returns (bytes memory) {
        uint256 var_a = var_a + (0x20 + (0x20 * store_a));
        if (!store_a) {
            var_c = 0x01;
            if ((0x20 + var_a) + (0x20 * store_a) > (0x20 + (0x20 + var_a))) {
                if (!0 < (var_a.length * 0x20)) {
                    return abi.encodePacked(0x20, var_a.length);
                }
            }
        }
    }
    
    /// @custom:selector    0x5d495aea
    /// @custom:signature   Unresolved_5d495aea() public returns (bytes memory)
    function Unresolved_5d495aea() public returns (bytes memory) {
        require(address(unresolved_481c6a75) == (address(msg.sender)));
        require(!store_a);
        var_c = 0x01;
        require((0x20 + (0x20 + var_e)) + (0x20 * store_a) > (0x20 + (0x20 + (0x20 + var_e))));
        require(store_a);
        require((keccak256(var_f) % store_a) < store_a);
        var_c = 0x01;
        unresolved_dfbf53ae = (address(storage_map_g[var_c])) | (uint96(unresolved_dfbf53ae));
        (bool success, bytes memory ret0) = address(storage_map_g[var_c] | (uint96(unresolved_dfbf53ae))).transfer(address(this).balance);
        emit Event_69ca02dd(address(unresolved_dfbf53ae), address(this).balance);
        uint256 var_e = var_e + 0x20;
        store_a = var_e.length;
        var_c = 0x01;
        if (!var_e.length) {
            if (!((var_e + 0x20) + (0x20 * var_e.length)) > (var_e + 0x20)) {
                if (!(keccak256(var_c) + store_a) > keccak256(var_c)) {
                    var_e = var_e + (0x20 + (0x20 * store_a));
                    if (!store_a) {
                        var_c = 0x01;
                        if ((0x20 + var_e) + (0x20 * store_a) > (0x20 + (0x20 + var_e))) {
                            if (!0 < (var_e.length * 0x20)) {
                                return abi.encodePacked(0x20, var_e.length);
                                if (store_a) {
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}