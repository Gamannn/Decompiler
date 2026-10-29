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
    address public owner;
    string public view22;
    string public view44;
    mapping(bytes32 => bytes32) storage_map_c;
    string public view62;
    string public view38;
    bytes32 store_p;
    string public view58;
    string public view42;
    string public view30;
    string public view56;
    string public view70;
    bytes32 store_n;
    bytes32 store_h;
    bytes32 store_s;
    string public view60;
    string public view46;
    bytes32 store_r;
    string public view64;
    string public view26;
    bytes32 store_d;
    string public view24;
    string public view40;
    bytes32 store_o;
    bytes32 store_m;
    bytes32 store_k;
    string public view50;
    string public view32;
    string public view48;
    string public view54;
    string public view68;
    string public view36;
    bytes32 store_q;
    bytes32 store_l;
    string public view66;
    string public view34;
    string public view52;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x915015c5
    /// @custom:signature   setColorBlack() public payable
    function setColorBlack() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_d = 0x01 + store_d;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x9db834fe
    /// @custom:signature   setColorPink() public payable
    function setColorPink() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_h = 0x01 + store_h;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x913fb60b
    /// @custom:signature   colorLeaderboard() public view returns (bytes memory)
    function colorLeaderboard() public view returns (bytes memory) {
        address var_a = address(msg.sender);
        return abi.encodePacked(storage_map_c[var_a], store_k, store_l, store_m, store_n, store_o, store_p, store_q, store_h, store_d, store_r, store_s);
    }
    
    /// @custom:selector    0x45cdb714
    /// @custom:signature   changeColorWhite() public payable
    function changeColorWhite() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_r = 0x01 + store_r;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x4c922a9f
    /// @custom:signature   changeColorPurple() public payable
    function changeColorPurple() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_q = 0x01 + store_q;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x469c8110
    /// @custom:signature   Unresolved_469c8110(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_469c8110(uint256 arg0) public {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_s = 0x14;
            store_s = 0x01 + store_s;
            var_a = 0x01 + store_s;
            storage_map_c[var_a] = (address(msg.sender)) | (uint96(storage_map_c[var_a]));
            var_a = keccak256(var_a);
            require(!0x46 == store_s);
            storage_map_c[var_a] = 0x01 + (((0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + ((!bytes1(storage_map_c[var_a])) * 0x0100)) & (storage_map_c[var_a]) / 0x02) + ((0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + ((!bytes1(storage_map_c[var_a])) * 0x0100)) & (storage_map_c[var_a]) / 0x02));
            require(0x1f < ((0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + ((!bytes1(storage_map_c[var_a])) * 0x0100)) & (storage_map_c[var_a]) / 0x02));
            var_a = keccak256(var_a);
            require(!((0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + ((!bytes1(storage_map_c[var_a])) * 0x0100)) & (storage_map_c[var_a])) / 0x02);
            require(!(keccak256(var_a) + ((0x1f + ((0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + ((!bytes1(storage_map_c[var_a])) * 0x0100)) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            var_b = 0x01;
            var_a = keccak256(var_a);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_b + (arg0 + (arg0));
            require(0x1f < (arg0));
            require(!arg0);
        }
    }
    
    /// @custom:selector    0x7d69f335
    /// @custom:signature   changeColorRed() public payable
    function changeColorRed() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_k = 0x01 + store_k;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x194f97ba
    /// @custom:signature   setColorGreen() public payable
    function setColorGreen() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_n = 0x01 + store_n;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x58990372
    /// @custom:signature   changeColorBlue() public payable
    function changeColorBlue() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_o = 0x01 + store_o;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(owner) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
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
    
    /// @custom:selector    0x84da7e38
    /// @custom:signature   setColorRed() public payable
    function setColorRed() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_k = 0x01 + store_k;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x43bd6e6f
    /// @custom:signature   changeColorYellow() public payable
    function changeColorYellow() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_m = 0x01 + store_m;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x3cbeb49a
    /// @custom:signature   setColorBlue() public payable
    function setColorBlue() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_o = 0x01 + store_o;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x6b3ad4f8
    /// @custom:signature   setColorWhite() public payable
    function setColorWhite() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_r = 0x01 + store_r;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0xb8ec59e4
    /// @custom:signature   changeColorOrange() public payable
    function changeColorOrange() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_l = 0x01 + store_l;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x0ce38276
    /// @custom:signature   setColorYellow() public payable
    function setColorYellow() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_m = 0x01 + store_m;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x45f9072b
    /// @custom:signature   setColorOrange() public payable
    function setColorOrange() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_l = 0x01 + store_l;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x168b4a53
    /// @custom:signature   changeColorBlack() public payable
    function changeColorBlack() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_d = 0x01 + store_d;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x2886d76f
    /// @custom:signature   setColorTeal() public payable
    function setColorTeal() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_p = 0x01 + store_p;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x4bef71ac
    /// @custom:signature   changeColorTeal() public payable
    function changeColorTeal() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_p = 0x01 + store_p;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0x95d84d99
    /// @custom:signature   setColorPurple() public payable
    function setColorPurple() public payable {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a]);
        if (msg.value == 0x08e1bc9bf04000) {
            store_q = 0x01 + store_q;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x08e1bc9bf04000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0xf5a23af0
    /// @custom:signature   myColorIs() public view returns (string memory)
    function myColorIs() public view returns (string memory) {
        return string(rlp.encodePacked(storage_map_c[var_a]));
    }
    
    /// @custom:selector    0x027bd9a8
    /// @custom:signature   changeColorGreen() public payable
    function changeColorGreen() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_n = 0x01 + store_n;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
    
    /// @custom:selector    0xaefe696b
    /// @custom:signature   changeColorPink() public payable
    function changeColorPink() public payable {
        address var_a = address(msg.sender);
        if (storage_map_c[var_a] > 0) {
            require(storage_map_c[var_a] > 0);
            store_h = 0x01 + store_h;
            var_a = address(msg.sender);
            storage_map_c[var_a] = 0x01 + storage_map_c[var_a];
            uint256 var_c = var_c + 0x40;
            var_a = keccak256(var_a);
            require(msg.value == 0x0470de4df82000);
            storage_map_c[var_a] = 0x01 + (var_c.length + var_c.length);
            require(0x1f < var_c.length);
            require(!var_c.length);
            require(!(keccak256(var_a) + ((0x1f + (((0x0100 * (!bytes1(storage_map_c[var_a]))) - 0x01) & (storage_map_c[var_a]) / 0x02)) / 0x20)) > keccak256(var_a));
            storage_map_c[var_a] = var_f;
            require(!((0x20 + var_c) + var_c.length) > (0x20 + var_c));
        }
    }
}