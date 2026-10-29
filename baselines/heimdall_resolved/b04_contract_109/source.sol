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
    string public constant name = "Netsolar";
    uint256 public constant INITIAL_SUPPLY = 3000000000;
    uint256 public constant decimals = 0;
    string public constant symbol = "NSN";
    
    mapping(bytes32 => bytes32) storage_map_a;
    address store_e;
    uint256 public totalSupply;
    address public owner;
    bytes32 store_d;
    
    event Approval(address, address, uint256);
    event Transfer(address, address, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        if (!arg1 > storage_map_a[var_a]) {
            var_a = msg.sender;
            storage_map_a[var_a] = storage_map_a[var_a] - arg1;
            var_a = address(arg0);
            if (!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]) {
                var_a = address(arg0);
                storage_map_a[var_a] = arg1 + storage_map_a[var_a];
                emit Transfer(msg.sender, address(arg0), arg1);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(address(arg1));
        address var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x77eefa5a
    /// @custom:signature   pullBack(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function pullBack(address arg0, address arg1, uint256 arg2) public {
        require(msg.sender == (address(owner)));
        address var_a = address(arg1);
        require(!arg2 < storage_map_a[var_a]);
        var_a = address(arg1);
        if (!(arg2 + storage_map_a[var_a]) < storage_map_a[var_a]) {
            var_a = address(arg1);
            storage_map_a[var_a] = arg2 + storage_map_a[var_a];
            var_a = address(arg0);
            if (!(arg2 + storage_map_a[var_a]) < storage_map_a[var_a]) {
                var_a = address(arg0);
                storage_map_a[var_a] = arg2 + storage_map_a[var_a];
                emit Transfer(address(arg1), address(arg0), arg2);
            }
        }
    }
    
    /// @custom:selector    0x8fe47625
    /// @custom:signature   showMyTokenBalance(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function showMyTokenBalance(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(msg.sender == (address(owner)));
        require(msg.sender == (address(owner)));
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xe87d31b6
    /// @custom:signature   NSN(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function NSN(address arg0) public {
        require(msg.sender == (address(owner)));
        require(msg.sender == (address(owner)));
        store_e = (address(arg0)) | (uint96(store_e));
        totalSupply = 0xb2d05e00;
        address var_a = address(arg0);
        storage_map_a[var_a] = 0xb2d05e00;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        require(msg.sender == (address(owner)));
        require(address(arg0));
        emit OwnershipTransferred(address(owner), address(arg0));
        owner = (uint96(owner)) | (address(arg0));
    }
}