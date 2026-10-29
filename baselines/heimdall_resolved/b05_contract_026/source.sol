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
    mapping(bytes32 => bytes32) storage_map_l;
    mapping(bytes32 => bytes32) storage_map_h;
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_i;
    bytes32 storage_map_m[hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff];
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_f;
    mapping(bytes32 => bytes32) storage_map_j;
    mapping(bytes32 => bytes32) storage_map_m;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 public hodlersCount;
    address public owner;
    mapping(bytes32 => bytes32) storage_map_d;
    address storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff];
    mapping(bytes32 => bytes32) storage_map_k;
    
    event Hodl(address, uint256, uint256, uint256);
    event Party(address, uint256, uint256);
    event Fee(address, uint256, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x5246b3ee
    /// @custom:signature   indexOfHodler(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function indexOfHodler(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xed09d19a
    /// @custom:signature   get3(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function get3(uint256 arg0) public view returns (bytes memory) {
        if (arg0 < hodlersCount) {
            if ((0x01 + arg0) < hodlersCount) {
                if ((arg0 + 0x02) < hodlersCount) {
                    var_a = address(storage_map_e[arg0 + 0x02] / 0x01);
                    return abi.encodePacked(address(storage_map_c[var_a] / 0x01), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a], address(storage_map_d[0x01 + arg0]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a], address(storage_map_e[arg0 + 0x02] / 0x01), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a]);
                }
            }
        }
    }
    
    /// @custom:selector    0x17ffc320
    /// @custom:signature   reclaimToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function reclaimToken(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        var_a = 0;
        var_c = address(owner);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x3618b290
    /// @custom:signature   hodlFor2y() public payable
    function hodlFor2y() public payable {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a]);
        var_a = address(msg.sender);
        storage_map_f[var_a] = msg.value + storage_map_f[var_a];
        require(!0x03c26700 > 0);
        var_a = address(msg.sender);
        emit Hodl(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] < (0x03c26700 + block.timestamp));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0x03c26700 + block.timestamp;
        storage_map_f[var_a] = 0x03c26700;
        var_a = address(msg.sender);
        emit Hodl(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        hodlersCount = 0x01 + hodlersCount;
        if (!hodlersCount > (0x01 + hodlersCount)) {
            var_a = 0x01;
            if (!(keccak256(var_a) + hodlersCount) > ((0x01 + hodlersCount) + keccak256(var_a))) {
            }
        }
    }
    
    /// @custom:selector    0x31184dc3
    /// @custom:signature   get2(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function get2(uint256 arg0) public view returns (bytes memory) {
        if (arg0 < hodlersCount) {
            if ((0x01 + arg0) < hodlersCount) {
                var_a = address(storage_map_d[0x01 + arg0]);
                return abi.encodePacked(address(storage_map_c[var_a]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a], address(storage_map_d[0x01 + arg0]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a]);
            }
        }
    }
    
    /// @custom:selector    0x35c05ab0
    /// @custom:signature   hodlFor3y() public payable
    function hodlFor3y() public payable {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a]);
        hodlersCount = 0x01 + hodlersCount;
        require(!hodlersCount > (0x01 + hodlersCount));
        var_a = 0x01;
        storage_map_h[var_a] = (address(msg.sender)) | (uint96(storage_map_h[var_a]));
        var_a = address(msg.sender);
        storage_map_f[var_a] = hodlersCount;
        var_a = address(msg.sender);
        storage_map_f[var_a] = msg.value + storage_map_f[var_a];
        require(!0x05a39a80 > 0);
        var_a = address(msg.sender);
        emit Hodl(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] < (0x05a39a80 + block.timestamp));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0x05a39a80 + block.timestamp;
        storage_map_f[var_a] = 0x05a39a80;
        var_a = address(msg.sender);
        emit Hodl(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = 0x01;
        if (!(keccak256(var_a) + hodlersCount) > ((0x01 + hodlersCount) + keccak256(var_a))) {
        }
    }
    
    /// @custom:selector    0x46205ac3
    /// @custom:signature   hodlFor1y() public payable
    function hodlFor1y() public payable {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a]);
        hodlersCount = 0x01 + hodlersCount;
        require(!hodlersCount > (0x01 + hodlersCount));
        var_a = 0x01;
        storage_map_h[var_a] = (address(msg.sender)) | (uint96(storage_map_h[var_a]));
        var_a = address(msg.sender);
        storage_map_f[var_a] = hodlersCount;
        var_a = address(msg.sender);
        storage_map_f[var_a] = msg.value + storage_map_f[var_a];
        require(!0x01e13380 > 0);
        var_a = address(msg.sender);
        emit Hodl(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] < (0x01e13380 + block.timestamp));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0x01e13380 + block.timestamp;
        storage_map_f[var_a] = 0x01e13380;
        var_a = address(msg.sender);
        emit Hodl(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = 0x01;
        if (!(keccak256(var_a) + hodlersCount) > ((0x01 + hodlersCount) + keccak256(var_a))) {
        }
    }
    
    /// @custom:selector    0x7a3b1e86
    /// @custom:signature   hodlers(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function hodlers(uint256 arg0) public view returns (address) {
        if (arg0 < hodlersCount) {
            var_a = 0x01;
            return address(storage_map_i[var_a]);
        }
    }
    
    /// @custom:selector    0x063b1566
    /// @custom:signature   partyTo(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function partyTo(address arg0) public {
        address var_a = address(arg0);
        require(storage_map_f[var_a] > 0);
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        require(!block.timestamp < storage_map_f[var_a]);
        require(address(msg.sender) == (address(arg0)));
        (bool success, bytes memory ret0) = address(owner).transfer((storage_map_f[var_a] * 0x0a) / 0x64);
        var_a = address(arg0);
        emit Fee(address(arg0), (storage_map_f[var_a] * 0x0a) / 0x64, storage_map_f[var_a] - block.timestamp);
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64));
        var_a = address(arg0);
        emit Party(address(arg0), storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64), storage_map_f[var_a]);
        var_a = address(arg0);
        require(storage_map_f[var_a] > 0);
        require(!(storage_map_f[var_a] + 0x01) < hodlersCount);
        require((hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < hodlersCount);
        var_a = 0x01;
        require((storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < hodlersCount);
        var_a = 0x01;
        storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = (address(storage_map_k[var_a]) * 0x01) | (uint96(storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff]));
        require((storage_map_f[var_a] - 0x01) < hodlersCount);
        var_a = address(storage_map_l[storage_map_f[var_a] - 0x01]);
        storage_map_f[var_a] = storage_map_f[var_a];
        hodlersCount = hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        require(!hodlersCount > (hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff));
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        var_a = 0x01;
        require(!(keccak256(var_a) + hodlersCount) > ((hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a)));
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_m[hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = 0;
        require(!(keccak256(var_a) + hodlersCount) > (0x01 + ((hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a))));
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_f[var_a]);
    }
    
    /// @custom:selector    0xf9255c64
    /// @custom:signature   lockedFor(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lockedFor(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x9c117f0f
    /// @custom:signature   get1(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function get1(uint256 arg0) public view returns (bytes memory) {
        if (arg0 < hodlersCount) {
            uint256 var_a = address(storage_map_c[var_a]);
            return abi.encodePacked(address(storage_map_c[var_a]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a]);
        }
    }
    
    /// @custom:selector    0x9bc289f1
    /// @custom:signature   lockedUntil(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function lockedUntil(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x354284f2
    /// @custom:signature   party() public
    function party() public {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a] > 0);
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        require(!block.timestamp < storage_map_f[var_a]);
        require(address(msg.sender) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer((storage_map_f[var_a] * 0x0a) / 0x64);
        var_a = address(msg.sender);
        emit Fee(address(msg.sender), (storage_map_f[var_a] * 0x0a) / 0x64, storage_map_f[var_a] - block.timestamp);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64));
        var_a = address(msg.sender);
        emit Party(address(msg.sender), storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64), storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] > 0);
        require(!(storage_map_f[var_a] + 0x01) < hodlersCount);
        require((hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < hodlersCount);
        var_a = 0x01;
        require((storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < hodlersCount);
        var_a = 0x01;
        storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = (address(storage_map_k[var_a]) * 0x01) | (uint96(storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff]));
        require((storage_map_f[var_a] - 0x01) < hodlersCount);
        var_a = address(storage_map_l[storage_map_f[var_a] - 0x01]);
        storage_map_f[var_a] = storage_map_f[var_a];
        hodlersCount = hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        require(!hodlersCount > (hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        var_a = 0x01;
        require(!(keccak256(var_a) + hodlersCount) > ((hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a)));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_m[hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = 0;
        require(!(keccak256(var_a) + hodlersCount) > (0x01 + ((hodlersCount + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a))));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_f[var_a]);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(address(arg0));
        emit OwnershipTransferred(address(owner), address(arg0));
        owner = (address(arg0)) | (uint96(owner));
    }
}