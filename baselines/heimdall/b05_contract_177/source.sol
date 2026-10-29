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
    mapping(bytes32 => bytes32) storage_map_h;
    address public unresolved_8da5cb5b;
    address public unresolved_521eb273;
    address public unresolved_6b31ee01;
    uint256 store_e;
    bytes32 store_i;
    address public unresolved_e30c3978;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public unresolved_a32bf597;
    
    event Event_8be0079c();
    
    /// @custom:selector    0xd1d16834
    /// @custom:signature   Unresolved_d1d16834(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d1d16834(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_6b31ee01 = (address(arg0)) | (uint96(unresolved_6b31ee01));
    }
    
    /// @custom:selector    0x626a99a8
    /// @custom:signature   Unresolved_626a99a8(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_626a99a8(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        store_e = arg0;
    }
    
    /// @custom:selector    0xa2fb1175
    /// @custom:signature   Unresolved_a2fb1175(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a2fb1175(uint256 arg0) public view returns (address) {
        uint256 var_b = arg0;
        return address(storage_map_f[var_b]);
    }
    
    /// @custom:selector    0x4e71e0c8
    /// @custom:signature   Unresolved_4e71e0c8() public
    function Unresolved_4e71e0c8() public {
        require(msg.sender == (address(unresolved_e30c3978)));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(unresolved_e30c3978));
        unresolved_8da5cb5b = (address(unresolved_e30c3978)) | (uint96(unresolved_8da5cb5b));
        unresolved_e30c3978 = uint96(unresolved_e30c3978);
    }
    
    /// @custom:selector    0x4129b2c9
    /// @custom:signature   Unresolved_4129b2c9(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4129b2c9(uint256 arg0) public view returns (address) {
        uint256 var_a = arg0;
        require(!address(storage_map_h[var_a]));
        var_a = arg0;
        return address(storage_map_h[var_a]);
        return address(unresolved_8da5cb5b);
    }
    
    /// @custom:selector    0x8aa5b2c3
    /// @custom:signature   Unresolved_8aa5b2c3(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8aa5b2c3(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_a32bf597 = arg0;
    }
    
    /// @custom:selector    0x3ff7d365
    /// @custom:signature   Unresolved_3ff7d365(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3ff7d365(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        return storage_map_h[var_a];
    }
    
    /// @custom:selector    0x2dcd4e41
    /// @custom:signature   Unresolved_2dcd4e41(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2dcd4e41(uint256 arg0) public {
        require(!unresolved_a32bf597 > block.timestamp);
        require(store_e);
        require(arg0 < ((block.timestamp - unresolved_a32bf597) / store_e));
        uint256 var_a = arg0;
        require(!address(storage_map_h[var_a]));
        var_a = arg0;
        require(msg.sender == (address(storage_map_h[var_a])));
        var_a = arg0;
        storage_map_h[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_h[var_a]);
    }
    
    /// @custom:selector    0x4903b0d1
    /// @custom:signature   Unresolved_4903b0d1(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4903b0d1(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0x98b9a2dc
    /// @custom:signature   Unresolved_98b9a2dc(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_98b9a2dc(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_521eb273 = (address(arg0)) | (uint96(unresolved_521eb273));
    }
    
    /// @custom:selector    0x776e831b
    /// @custom:signature   Unresolved_776e831b(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_776e831b(uint256 arg0) public view returns (uint256) {
        require(!unresolved_a32bf597 > arg0);
        require(store_e);
        return (arg0 - unresolved_a32bf597) / store_e;
    }
    
    /// @custom:selector    0xc07904ac
    /// @custom:signature   Unresolved_c07904ac(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c07904ac(address arg0) public payable {
        require(!msg.value < store_i);
        require(!unresolved_a32bf597 > block.timestamp);
        require(store_e);
        require(msg.value);
        require(msg.value);
        require(((0x14 * msg.value) / msg.value) == 0x14);
        require(0x64);
        require(msg.value);
        require(msg.value);
        require(((0x0f * msg.value) / msg.value) == 0x0f);
        require(0x64);
        require(msg.value);
        require(msg.value);
        require(((0x0f * msg.value) / msg.value) == 0x0f);
        require(0x64);
        uint256 var_a = (block.timestamp - unresolved_a32bf597) / store_e;
        storage_map_h[var_a] = (address(arg0)) | (uint96(storage_map_h[var_a]));
        require(!(msg.value + storage_map_h[var_a]) < storage_map_h[var_a]);
        require(!((0x14 * msg.value) / 0x64) > (msg.value + storage_map_h[var_a]));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_e30c3978 = (address(arg0)) | (uint96(unresolved_e30c3978));
    }
}