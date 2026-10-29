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
    string public constant name = "ETHER Chip";
    uint256 public constant decimals = 18;
    string public constant symbol = "ECH";
    
    mapping(bytes32 => bytes32) storage_map_h;
    address store_a;
    bool public distributionFinished;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public totalRemaining;
    uint256 public valueToGive;
    uint256 public totalSupply;
    uint256 public totalDistributed;
    uint256 public tokenPerETH;
    
    event DistrFinished();
    event Approval(address, address, uint256);
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        require(address(store_a) == (address(msg.sender)));
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!msg.data.length < 0x44);
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x68f8fc10
    /// @custom:signature   buyToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function buyToken(address arg0, uint256 arg1) public {
        require(!bytes1(distributionFinished));
        require(tokenPerETH);
        require(tokenPerETH);
        require(((arg1 * tokenPerETH) / tokenPerETH) == arg1);
        require(0x0de0b6b3a7640000);
        require(arg1 < 0x2386f26fc10000);
        require(!arg1 < 0x016345785d8a0000);
        require(arg1 < 0x016345785d8a0000);
        require(!arg1 < 0x0de0b6b3a7640000);
        require(arg1 < 0x0de0b6b3a7640000);
        require(!(((((arg1 * tokenPerETH) / 0x0de0b6b3a7640000) * 0x1e) / 0x64) + ((arg1 * tokenPerETH) / 0x0de0b6b3a7640000)) < ((arg1 * tokenPerETH) / 0x0de0b6b3a7640000));
        require(!(((((arg1 * tokenPerETH) / 0x0de0b6b3a7640000) * 0x1e) / 0x64) + ((arg1 * tokenPerETH) / 0x0de0b6b3a7640000)) > totalRemaining);
        require(!bytes1(distributionFinished));
        if (!(((((arg1 * tokenPerETH) / 0x0de0b6b3a7640000) * 0x1e) / 0x64) + ((arg1 * tokenPerETH) / 0x0de0b6b3a7640000) + totalDistributed) < totalDistributed) {
            totalDistributed = (((((arg1 * tokenPerETH) / 0x0de0b6b3a7640000) * 0x1e) / 0x64) + ((arg1 * tokenPerETH) / 0x0de0b6b3a7640000)) + totalDistributed;
            if (!(((((arg1 * tokenPerETH) / 0x0de0b6b3a7640000) * 0x1e) / 0x64) + ((arg1 * tokenPerETH) / 0x0de0b6b3a7640000)) > totalRemaining) {
                if (arg1 < 0x0de0b6b3a7640000) {
                }
                if (arg1 < 0x016345785d8a0000) {
                }
                if (arg1 < 0x016345785d8a0000) {
                    if (!arg1 < 0x0de0b6b3a7640000) {
                    }
                    if (arg1 < 0x016345785d8a0000) {
                    }
                }
                if (arg1 < 0x2386f26fc10000) {
                }
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!msg.data.length < 0x64);
        require(address(arg1));
        address var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = arg2 + storage_map_b[var_a];
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x9b1cbccc
    /// @custom:signature   finishDistribution() public returns (bool)
    function finishDistribution() public returns (bool) {
        require(address(store_a) == (address(msg.sender)));
        require(!bytes1(distributionFinished));
        distributionFinished = 0x01 | (uint248(distributionFinished));
        emit DistrFinished();
        return 0x01;
    }
    
    /// @custom:selector    0x8a56f3ee
    /// @custom:signature   burnFrom(uint256 arg0, address arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function burnFrom(uint256 arg0, address arg1) public view {
        require(address(store_a) == (address(msg.sender)));
        address var_a = address(arg1);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(arg1);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xf9f92be4
    /// @custom:signature   blacklist(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function blacklist(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b]));
    }
    
    /// @custom:selector    0xc489744b
    /// @custom:signature   getTokenBalance(address arg0, address arg1) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function getTokenBalance(address arg0, address arg1) public returns (uint256) {
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(store_a) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(store_a).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x2195845f
    /// @custom:signature   withdrawAltcoinTokens(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdrawAltcoinTokens(address arg0) public returns (bool) {
        require(address(store_a) == (address(msg.sender)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(store_a);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        if (!arg1) {
            var_a = address(arg0);
            if (!storage_map_b[var_a]) {
                return 0;
                var_a = address(arg0);
                storage_map_b[var_a] = arg1;
                emit Approval(address(msg.sender), address(arg0), arg1);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x3d18bb7f
    /// @custom:signature   HP() public
    function HP() public {
        store_a = (address(msg.sender)) | (uint96(store_a));
        require(!bytes1(distributionFinished));
        require(!(0x0813f3978f89409844000000 + totalDistributed) < totalDistributed);
        totalDistributed = 0x0813f3978f89409844000000 + totalDistributed;
        require(!0x0813f3978f89409844000000 > totalRemaining);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(store_a) == (address(msg.sender)));
        if (!address(arg0)) {
            store_a = (address(arg0)) | (uint96(store_a));
        }
    }
}