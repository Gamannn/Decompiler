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
    string public symbol;
    bytes32 store_k;
    bytes32 store_e;
    string public name;
    address public owner;
    uint256 public totalSupply;
    bool public decimals;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 store_f;
    uint256 store_d;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(msg.sender)) == (address(owner)));
        require(!(address(msg.sender)) == (address(owner)));
        require(!(address(msg.sender)) == (address(owner)));
        require(!(address(msg.sender)) == (address(owner)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!(address(owner)) == (address(msg.sender)));
        require(!arg1 > 0);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        require((arg1 + storage_map_c[var_a]) < storage_map_c[var_a]);
        require(!(arg1 + storage_map_c[var_a]) < storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = arg1 + storage_map_c[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        return 0;
        return 0;
        if (!block.timestamp < (0x02c7ea00 + store_d)) {
            return 0;
            return 0;
            if (!block.timestamp < (0x01da9c00 + store_d)) {
                return 0;
                return 0;
                if (!block.timestamp < (0xed4e00 + store_d)) {
                    return 0;
                    return 0;
                    if (block.timestamp > (0x151800 + store_e)) {
                        if (block.timestamp > (0x151800 + store_e)) {
                            return 0;
                            return 0;
                            if (block.timestamp > store_e) {
                                if (block.timestamp > store_e) {
                                    return 0;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public view returns (bool) {
        require(!arg2 > 0);
        var_a = address(msg.sender);
        var_a = address(arg1);
        require((arg2 + storage_map_c[var_a]) < storage_map_c[var_a]);
        require(!(arg2 + storage_map_c[var_a]) < storage_map_c[var_a]);
        return 0;
    }
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   drain() public
    function drain() public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x7fa8c158
    /// @custom:signature   startICO() public
    function startICO() public {
        require(address(owner) == (address(msg.sender)));
        store_d = block.timestamp;
        store_f = 0x28de80 + block.timestamp;
        store_g = 0;
        store_e = 0;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_c[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x4f248409
    /// @custom:signature   endICO() public
    function endICO() public {
        require(address(owner) == (address(msg.sender)));
        store_k = 0x01 | (uint248(store_k));
        address var_a = address(owner);
        if (!storage_map_c[var_a] > 0x763bfbd22000) {
            var_a = address(owner);
            totalSupply = 0x763bfbd22000 + (totalSupply - storage_map_c[var_a]);
            storage_map_c[var_a] = 0x763bfbd22000;
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a];
        var_a = address(owner);
        storage_map_c[var_a] = 0;
        owner = (uint96(owner)) | (address(arg0));
    }
}