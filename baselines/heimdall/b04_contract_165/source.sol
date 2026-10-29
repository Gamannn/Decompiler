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
    address public unresolved_8da5cb5b;
    string public unresolved_b08ba6a1;
    string public unresolved_45c8e118;
    mapping(bytes32 => bytes32) storage_map_c;
    string public unresolved_cf6bd8b9;
    string public unresolved_b5128f66;
    bytes32 store_p;
    string public unresolved_c3ceb939;
    string public unresolved_55be1168;
    string public unresolved_8c41399c;
    string public unresolved_775ee3ef;
    string public unresolved_07dda675;
    bytes32 store_n;
    bytes32 store_h;
    bytes32 store_s;
    string public unresolved_63c43415;
    string public unresolved_f5419108;
    bytes32 store_r;
    string public unresolved_1a699085;
    string public unresolved_d933dac7;
    bytes32 store_d;
    string public unresolved_565e2220;
    string public unresolved_b6b3d325;
    bytes32 store_o;
    bytes32 store_m;
    bytes32 store_k;
    string public unresolved_2dd28736;
    string public unresolved_dc5418b1;
    string public unresolved_ee7f9c47;
    string public unresolved_de1446e8;
    string public unresolved_ce383ec7;
    string public unresolved_11886bd4;
    bytes32 store_q;
    bytes32 store_l;
    string public unresolved_34ae6984;
    string public unresolved_409c962e;
    string public unresolved_9739203b;
    
    event Event_8be0079c();
    
    /// @custom:selector    0x915015c5
    /// @custom:signature   Unresolved_915015c5() public payable
    function Unresolved_915015c5() public payable {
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
    /// @custom:signature   Unresolved_9db834fe() public payable
    function Unresolved_9db834fe() public payable {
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
    /// @custom:signature   Unresolved_913fb60b() public view returns (bytes memory)
    function Unresolved_913fb60b() public view returns (bytes memory) {
        address var_a = address(msg.sender);
        return abi.encodePacked(storage_map_c[var_a], store_k, store_l, store_m, store_n, store_o, store_p, store_q, store_h, store_d, store_r, store_s);
    }
    
    /// @custom:selector    0x45cdb714
    /// @custom:signature   Unresolved_45cdb714() public payable
    function Unresolved_45cdb714() public payable {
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
    /// @custom:signature   Unresolved_4c922a9f() public payable
    function Unresolved_4c922a9f() public payable {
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
    /// @custom:signature   Unresolved_7d69f335() public payable
    function Unresolved_7d69f335() public payable {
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
    /// @custom:signature   Unresolved_194f97ba() public payable
    function Unresolved_194f97ba() public payable {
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
    /// @custom:signature   Unresolved_58990372() public payable
    function Unresolved_58990372() public payable {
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
    /// @custom:signature   Unresolved_3ccfd60b() public
    function Unresolved_3ccfd60b() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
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
    
    /// @custom:selector    0x84da7e38
    /// @custom:signature   Unresolved_84da7e38() public payable
    function Unresolved_84da7e38() public payable {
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
    /// @custom:signature   Unresolved_43bd6e6f() public payable
    function Unresolved_43bd6e6f() public payable {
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
    /// @custom:signature   Unresolved_3cbeb49a() public payable
    function Unresolved_3cbeb49a() public payable {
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
    /// @custom:signature   Unresolved_6b3ad4f8() public payable
    function Unresolved_6b3ad4f8() public payable {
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
    /// @custom:signature   Unresolved_b8ec59e4() public payable
    function Unresolved_b8ec59e4() public payable {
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
    /// @custom:signature   Unresolved_0ce38276() public payable
    function Unresolved_0ce38276() public payable {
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
    /// @custom:signature   Unresolved_45f9072b() public payable
    function Unresolved_45f9072b() public payable {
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
    /// @custom:signature   Unresolved_168b4a53() public payable
    function Unresolved_168b4a53() public payable {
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
    /// @custom:signature   Unresolved_2886d76f() public payable
    function Unresolved_2886d76f() public payable {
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
    /// @custom:signature   Unresolved_4bef71ac() public payable
    function Unresolved_4bef71ac() public payable {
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
    /// @custom:signature   Unresolved_95d84d99() public payable
    function Unresolved_95d84d99() public payable {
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
    /// @custom:signature   Unresolved_f5a23af0() public view returns (string memory)
    function Unresolved_f5a23af0() public view returns (string memory) {
        return string(rlp.encodePacked(storage_map_c[var_a]));
    }
    
    /// @custom:selector    0x027bd9a8
    /// @custom:signature   Unresolved_027bd9a8() public payable
    function Unresolved_027bd9a8() public payable {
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
    /// @custom:signature   Unresolved_aefe696b() public payable
    function Unresolved_aefe696b() public payable {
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