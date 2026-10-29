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
    address store_j;
    mapping(bytes32 => bytes32) storage_map_h;
    address public unresolved_d426b5d4;
    address public unresolved_1c75f085;
    uint256 public unresolved_43031e9b;
    uint256 public unresolved_57e871e7;
    uint256 public unresolved_7a921662;
    uint256 public unresolved_0ac67e2f;
    bytes32 store_g;
    uint256 public unresolved_a4033cfa;
    mapping(bytes32 => bytes32) storage_map_l;
    uint256 public unresolved_197b0c99;
    
    
    /// @custom:selector    0xf71d96cb
    /// @custom:signature   Unresolved_f71d96cb(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f71d96cb(uint256 arg0) public view returns (address) {
        if (arg0 < store_g) {
            var_a = 0x01;
            return address(storage_map_h[var_a]);
        }
    }
    
    /// @custom:selector    0x65225665
    /// @custom:signature   Unresolved_65225665(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_65225665(uint256 arg0) public view returns (address) {
        if (arg0 < store_g) {
            var_a = 0x01;
            return address(storage_map_h[var_a]);
        }
    }
    
    /// @custom:selector    0x81c648e2
    /// @custom:signature   Unresolved_81c648e2() public payable
    function Unresolved_81c648e2() public payable {
        require(!msg.value < unresolved_0ac67e2f);
        unresolved_a4033cfa = blockhash(unresolved_57e871e7);
        unresolved_7a921662 = blockhash(unresolved_57e871e7);
        require(!blockhash(unresolved_57e871e7));
        store_g = 0x01 + store_g;
        var_a = 0x01;
        store_j = msg.sender | (uint96(store_j));
        unresolved_43031e9b = var_a + store_g;
    }
    
    /// @custom:selector    0x134f1893
    /// @custom:signature   Unresolved_134f1893() public
    function Unresolved_134f1893() public {
        unresolved_a4033cfa = blockhash(unresolved_57e871e7);
        unresolved_7a921662 = blockhash(unresolved_57e871e7);
        require(blockhash(unresolved_57e871e7));
        require(unresolved_43031e9b);
        unresolved_197b0c99 = unresolved_7a921662 % unresolved_43031e9b;
        require((unresolved_7a921662 % unresolved_43031e9b) < store_g);
        var_a = 0x01;
        unresolved_d426b5d4 = (address(storage_map_l[var_a])) | (uint96(unresolved_d426b5d4));
        (bool success, bytes memory ret0) = address(unresolved_1c75f085).transfer(0x0a * (address(this).balance / 0x64));
        (bool success, bytes memory ret0) = address(unresolved_d426b5d4).transfer(address(this).balance - (0x0a * (address(this).balance / 0x64)));
    }
}