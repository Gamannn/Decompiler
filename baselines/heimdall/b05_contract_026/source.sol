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
    bytes32 storage_map_m[unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff];
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_f;
    mapping(bytes32 => bytes32) storage_map_j;
    mapping(bytes32 => bytes32) storage_map_m;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 public unresolved_1efdebb2;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_d;
    address storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff];
    mapping(bytes32 => bytes32) storage_map_k;
    
    event Event_546e28dd();
    event Event_c41da185();
    event Event_c1e1261f();
    event Event_8be0079c();
    
    /// @custom:selector    0x5246b3ee
    /// @custom:signature   Unresolved_5246b3ee(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_5246b3ee(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xed09d19a
    /// @custom:signature   Unresolved_ed09d19a(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ed09d19a(uint256 arg0) public view returns (bytes memory) {
        if (arg0 < unresolved_1efdebb2) {
            if ((0x01 + arg0) < unresolved_1efdebb2) {
                if ((arg0 + 0x02) < unresolved_1efdebb2) {
                    var_a = address(storage_map_e[arg0 + 0x02] / 0x01);
                    return abi.encodePacked(address(storage_map_c[var_a] / 0x01), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a], address(storage_map_d[0x01 + arg0]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a], address(storage_map_e[arg0 + 0x02] / 0x01), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a]);
                }
            }
        }
    }
    
    /// @custom:selector    0x17ffc320
    /// @custom:signature   Unresolved_17ffc320(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_17ffc320(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_a = 0;
        var_c = address(unresolved_8da5cb5b);
        uint256 var_d = var_e.length;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x3618b290
    /// @custom:signature   Unresolved_3618b290() public payable
    function Unresolved_3618b290() public payable {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a]);
        var_a = address(msg.sender);
        storage_map_f[var_a] = msg.value + storage_map_f[var_a];
        require(!0x03c26700 > 0);
        var_a = address(msg.sender);
        emit Event_546e28dd(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] < (0x03c26700 + block.timestamp));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0x03c26700 + block.timestamp;
        storage_map_f[var_a] = 0x03c26700;
        var_a = address(msg.sender);
        emit Event_546e28dd(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        unresolved_1efdebb2 = 0x01 + unresolved_1efdebb2;
        if (!unresolved_1efdebb2 > (0x01 + unresolved_1efdebb2)) {
            var_a = 0x01;
            if (!(keccak256(var_a) + unresolved_1efdebb2) > ((0x01 + unresolved_1efdebb2) + keccak256(var_a))) {
            }
        }
    }
    
    /// @custom:selector    0x31184dc3
    /// @custom:signature   Unresolved_31184dc3(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_31184dc3(uint256 arg0) public view returns (bytes memory) {
        if (arg0 < unresolved_1efdebb2) {
            if ((0x01 + arg0) < unresolved_1efdebb2) {
                var_a = address(storage_map_d[0x01 + arg0]);
                return abi.encodePacked(address(storage_map_c[var_a]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a], address(storage_map_d[0x01 + arg0]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a]);
            }
        }
    }
    
    /// @custom:selector    0x35c05ab0
    /// @custom:signature   Unresolved_35c05ab0() public payable
    function Unresolved_35c05ab0() public payable {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a]);
        unresolved_1efdebb2 = 0x01 + unresolved_1efdebb2;
        require(!unresolved_1efdebb2 > (0x01 + unresolved_1efdebb2));
        var_a = 0x01;
        storage_map_h[var_a] = (address(msg.sender)) | (uint96(storage_map_h[var_a]));
        var_a = address(msg.sender);
        storage_map_f[var_a] = unresolved_1efdebb2;
        var_a = address(msg.sender);
        storage_map_f[var_a] = msg.value + storage_map_f[var_a];
        require(!0x05a39a80 > 0);
        var_a = address(msg.sender);
        emit Event_546e28dd(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] < (0x05a39a80 + block.timestamp));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0x05a39a80 + block.timestamp;
        storage_map_f[var_a] = 0x05a39a80;
        var_a = address(msg.sender);
        emit Event_546e28dd(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = 0x01;
        if (!(keccak256(var_a) + unresolved_1efdebb2) > ((0x01 + unresolved_1efdebb2) + keccak256(var_a))) {
        }
    }
    
    /// @custom:selector    0x46205ac3
    /// @custom:signature   Unresolved_46205ac3() public payable
    function Unresolved_46205ac3() public payable {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a]);
        unresolved_1efdebb2 = 0x01 + unresolved_1efdebb2;
        require(!unresolved_1efdebb2 > (0x01 + unresolved_1efdebb2));
        var_a = 0x01;
        storage_map_h[var_a] = (address(msg.sender)) | (uint96(storage_map_h[var_a]));
        var_a = address(msg.sender);
        storage_map_f[var_a] = unresolved_1efdebb2;
        var_a = address(msg.sender);
        storage_map_f[var_a] = msg.value + storage_map_f[var_a];
        require(!0x01e13380 > 0);
        var_a = address(msg.sender);
        emit Event_546e28dd(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] < (0x01e13380 + block.timestamp));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0x01e13380 + block.timestamp;
        storage_map_f[var_a] = 0x01e13380;
        var_a = address(msg.sender);
        emit Event_546e28dd(address(msg.sender), msg.value, storage_map_f[var_a], storage_map_f[var_a]);
        var_a = 0x01;
        if (!(keccak256(var_a) + unresolved_1efdebb2) > ((0x01 + unresolved_1efdebb2) + keccak256(var_a))) {
        }
    }
    
    /// @custom:selector    0x7a3b1e86
    /// @custom:signature   Unresolved_7a3b1e86(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7a3b1e86(uint256 arg0) public view returns (address) {
        if (arg0 < unresolved_1efdebb2) {
            var_a = 0x01;
            return address(storage_map_i[var_a]);
        }
    }
    
    /// @custom:selector    0x063b1566
    /// @custom:signature   Unresolved_063b1566(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_063b1566(address arg0) public {
        address var_a = address(arg0);
        require(storage_map_f[var_a] > 0);
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        require(!block.timestamp < storage_map_f[var_a]);
        require(address(msg.sender) == (address(arg0)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer((storage_map_f[var_a] * 0x0a) / 0x64);
        var_a = address(arg0);
        emit Event_c1e1261f(address(arg0), (storage_map_f[var_a] * 0x0a) / 0x64, storage_map_f[var_a] - block.timestamp);
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64));
        var_a = address(arg0);
        emit Event_c41da185(address(arg0), storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64), storage_map_f[var_a]);
        var_a = address(arg0);
        require(storage_map_f[var_a] > 0);
        require(!(storage_map_f[var_a] + 0x01) < unresolved_1efdebb2);
        require((unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < unresolved_1efdebb2);
        var_a = 0x01;
        require((storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < unresolved_1efdebb2);
        var_a = 0x01;
        storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = (address(storage_map_k[var_a]) * 0x01) | (uint96(storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff]));
        require((storage_map_f[var_a] - 0x01) < unresolved_1efdebb2);
        var_a = address(storage_map_l[storage_map_f[var_a] - 0x01]);
        storage_map_f[var_a] = storage_map_f[var_a];
        unresolved_1efdebb2 = unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        require(!unresolved_1efdebb2 > (unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff));
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        var_a = 0x01;
        require(!(keccak256(var_a) + unresolved_1efdebb2) > ((unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a)));
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_m[unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = 0;
        require(!(keccak256(var_a) + unresolved_1efdebb2) > (0x01 + ((unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a))));
        var_a = address(arg0);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_f[var_a]);
    }
    
    /// @custom:selector    0xf9255c64
    /// @custom:signature   Unresolved_f9255c64(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f9255c64(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x9c117f0f
    /// @custom:signature   Unresolved_9c117f0f(uint256 arg0) public view returns (bytes memory)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_9c117f0f(uint256 arg0) public view returns (bytes memory) {
        if (arg0 < unresolved_1efdebb2) {
            uint256 var_a = address(storage_map_c[var_a]);
            return abi.encodePacked(address(storage_map_c[var_a]), storage_map_f[var_a], storage_map_f[var_a], storage_map_f[var_a]);
        }
    }
    
    /// @custom:selector    0x9bc289f1
    /// @custom:signature   Unresolved_9bc289f1(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9bc289f1(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x354284f2
    /// @custom:signature   Unresolved_354284f2() public
    function Unresolved_354284f2() public {
        address var_a = address(msg.sender);
        require(storage_map_f[var_a] > 0);
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        require(!block.timestamp < storage_map_f[var_a]);
        require(address(msg.sender) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer((storage_map_f[var_a] * 0x0a) / 0x64);
        var_a = address(msg.sender);
        emit Event_c1e1261f(address(msg.sender), (storage_map_f[var_a] * 0x0a) / 0x64, storage_map_f[var_a] - block.timestamp);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64));
        var_a = address(msg.sender);
        emit Event_c41da185(address(msg.sender), storage_map_f[var_a] - ((storage_map_f[var_a] * 0x0a) / 0x64), storage_map_f[var_a]);
        var_a = address(msg.sender);
        require(storage_map_f[var_a] > 0);
        require(!(storage_map_f[var_a] + 0x01) < unresolved_1efdebb2);
        require((unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < unresolved_1efdebb2);
        var_a = 0x01;
        require((storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) < unresolved_1efdebb2);
        var_a = 0x01;
        storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = (address(storage_map_k[var_a]) * 0x01) | (uint96(storage_map_j[storage_map_f[var_a] + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff]));
        require((storage_map_f[var_a] - 0x01) < unresolved_1efdebb2);
        var_a = address(storage_map_l[storage_map_f[var_a] - 0x01]);
        storage_map_f[var_a] = storage_map_f[var_a];
        unresolved_1efdebb2 = unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        require(!unresolved_1efdebb2 > (unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        var_a = 0x01;
        require(!(keccak256(var_a) + unresolved_1efdebb2) > ((unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a)));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_m[unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff] = 0;
        require(!(keccak256(var_a) + unresolved_1efdebb2) > (0x01 + ((unresolved_1efdebb2 + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) + keccak256(var_a))));
        var_a = address(msg.sender);
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        storage_map_f[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_f[var_a]);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(arg0));
        emit Event_8be0079c(address(unresolved_8da5cb5b), address(arg0));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
}