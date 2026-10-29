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
    uint256 public constant decimals = 18;
    
    bytes32 store_k;
    bytes32 store_a;
    address store_c;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public distributionFinished;
    uint256 public totalDistributed;
    uint256 public value;
    uint256 public totalSupply;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public totalRemaining;
    mapping(bytes32 => bytes32) storage_map_j;
    
    event DistrFinished();
    event Approval(address, address, uint256);
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   name() public view returns (string memory)
    function name() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                var_c = 0x05;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        require(msg.sender == (address(store_c)));
        address var_a = msg.sender;
        require(!arg0 > storage_map_d[var_a]);
        var_a = msg.sender;
        if (!arg0 > storage_map_d[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!msg.data.length < 0x44);
        require(address(arg0));
        address var_a = msg.sender;
        require(!arg1 > storage_map_d[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        emit Transfer(msg.sender, address(arg0), arg1);
        return 0x01;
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
        require(!arg2 > storage_map_d[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = msg.sender;
        require(!arg2 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_d[var_a]) < storage_map_d[var_a]);
        var_a = address(arg1);
        storage_map_d[var_a] = arg2 + storage_map_d[var_a];
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x9b1cbccc
    /// @custom:signature   finishDistribution() public returns (bool)
    function finishDistribution() public returns (bool) {
        require(msg.sender == (address(store_c)));
        require(!bytes1(distributionFinished));
        distributionFinished = 0x01 | (uint248(distributionFinished));
        emit DistrFinished();
        return 0x01;
    }
    
    /// @custom:selector    0xaa6ca808
    /// @custom:signature   getTokens() public payable
    function getTokens() public payable {
        require(!bytes1(distributionFinished));
        address var_a = msg.sender;
        require(!bytes1(storage_map_d[var_a]));
        require(!value > totalRemaining);
        value = totalRemaining;
        require(!value > totalRemaining);
        require(!bytes1(distributionFinished));
        require(!(value + totalDistributed) < totalDistributed);
        totalDistributed = value + totalDistributed;
        require(!value > totalRemaining);
    }
    
    /// @custom:selector    0xf9f92be4
    /// @custom:signature   blacklist(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function blacklist(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_j[var_b]));
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   symbol() public view returns (string memory)
    function symbol() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_k & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_k)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_k & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_k)))) / 0x02) {
            if (0x1f < (store_k & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_k))) / 0x02)) {
                var_c = 0x06;
                if ((var_a + 0x20) + (store_k & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_k))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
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
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(msg.sender == (address(store_c)));
        (bool success, bytes memory ret0) = address(store_c).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xe58fc54c
    /// @custom:signature   withdrawForeignTokens(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdrawForeignTokens(address arg0) public returns (bool) {
        require(msg.sender == (address(store_c)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(store_c);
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
            if (!storage_map_d[var_a]) {
                return 0;
                var_a = address(arg0);
                storage_map_d[var_a] = arg1;
                emit Approval(msg.sender, address(arg0), arg1);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(store_c)));
        if (!address(arg0)) {
            store_c = (address(arg0)) | (uint96(store_c));
        }
    }
}