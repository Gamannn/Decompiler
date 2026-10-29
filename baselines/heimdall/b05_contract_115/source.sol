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
    uint256 public constant unresolved_79099e15 = 5000000;
    uint256 public constant unresolved_43dbb2de = 10000000000000000000000;
    uint256 public constant unresolved_b4495b7d = 100000;
    uint256 public constant unresolved_d399354b = 15000;
    uint256 public constant unresolved_d5356b7d = 2;
    uint256 public constant unresolved_b9408373 = 500;
    uint256 public constant unresolved_372c6533 = 1523465678;
    uint256 public constant unresolved_bc6e6604 = 1000;
    uint256 public constant unresolved_f90c3f27 = 15552000;
    uint256 public constant unresolved_f47c84c5 = 10000000;
    uint256 public constant unresolved_313ce567 = 18;
    uint256 public constant unresolved_9c70b899 = 30000000000000000000;
    uint256 public constant unresolved_71140942 = 200000000000000000000;
    
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_e;
    string public unresolved_06fdde03;
    bool public unresolved_6eabcd69;
    bytes32 store_b;
    address public unresolved_7af327a0;
    address public unresolved_664a1ad6;
    bool public unresolved_67de81e8;
    address public unresolved_8da5cb5b;
    string public unresolved_95d89b41;
    mapping(bytes32 => bytes32) storage_map_k;
    uint256 public unresolved_545599ff;
    
    event Event_bc48fdad();
    event Event_2748503f();
    event Event_8c5be1e5();
    event Event_8c9a4f13();
    event Event_d7dee270();
    event Event_ddf252ad();
    event Event_ccc39d7d();
    
    /// @custom:selector    0x4a5dddd2
    /// @custom:signature   Unresolved_4a5dddd2(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4a5dddd2(address arg0) public view {
        require(!bytes1(store_b));
        require(!bytes1(unresolved_6eabcd69));
        require(!block.timestamp > unresolved_545599ff);
        require(!block.timestamp > unresolved_545599ff);
        require(!bytes1(unresolved_6eabcd69 / 0x0100));
        require(!block.timestamp > unresolved_545599ff);
        require(msg.value > 0);
        address var_a = address(arg0);
        require(bytes1(storage_map_e[var_a]));
        require(!0x01f4);
        require(!0x01f4);
        require(0x0de0b6b3a7640000 > 0);
        if (0x0de0b6b3a7640000) {
            require(0x0de0b6b3a7640000);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x1e8480);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x07a120);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x0186a0);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x61a8);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x2710);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x1388);
        }
        require(0x01f4);
        require(((msg.value * 0x01f4) / 0x01f4) == msg.value);
        require(!block.timestamp < 0x5ace3dce);
        var_a = address(arg0);
        require(!(msg.value + storage_map_e[var_a]) < storage_map_e[var_a]);
        require(!(msg.value + storage_map_e[var_a]) > 0x01a055690d9db80000);
    }
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   Unresolved_83197ef0() public
    function Unresolved_83197ef0() public {
        require(!bytes1(store_b));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(unresolved_6eabcd69));
        require(!address(this).balance);
        selfdestruct(address(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x4449307b
    /// @custom:signature   Unresolved_4449307b(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4449307b(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(store_b));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(unresolved_6eabcd69));
        require(!block.timestamp > unresolved_545599ff);
        require(!block.timestamp > unresolved_545599ff);
        address var_a = address(arg0);
        storage_map_e[var_a] = arg1 | (uint248(storage_map_e[var_a]));
        emit Event_ccc39d7d(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x946d1480
    /// @custom:signature   Unresolved_946d1480(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_946d1480(uint256 arg0) public pure returns (uint256) {
        require(!0x01f4);
        require(!0x01f4);
        require(0x0de0b6b3a7640000 > 0);
        require(0x0de0b6b3a7640000);
        return (arg0 * 0x01f4) / 0x0de0b6b3a7640000;
        require(0x01f4);
        require(((arg0 * 0x01f4) / 0x01f4) == arg0);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(bytes1(unresolved_6eabcd69 / 0x0100));
        var_a = address(msg.sender);
        require(!arg2 > storage_map_e[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - arg2;
        var_a = address(arg0);
        require(!arg2 > storage_map_e[var_a]);
        uint256 var_c = arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        require(arg2);
        var_a = address(arg0);
        require(!arg2 > storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = storage_map_e[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_e[var_a]) < storage_map_e[var_a]);
        var_a = address(arg1);
        storage_map_e[var_a] = var_c + storage_map_e[var_a];
        require(!(address(unresolved_7af327a0)) == (address(arg1)));
        store_b = uint248(store_b);
        return 0x01;
        uint256 var_d = 0;
        address var_e = address(msg.sender);
        uint256 var_f = arg2;
        require(address(unresolved_7af327a0).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7af327a0).{ gas: gasleft() - 0x02c6, value: var_d ether }Unresolved_25fda176(var_e, var_f); // call
        require(var_g.length);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0x39f95e63
    /// @custom:signature   Unresolved_39f95e63() public returns (bool)
    function Unresolved_39f95e63() public returns (bool) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(!bytes1(unresolved_6eabcd69));
        require(!block.timestamp > unresolved_545599ff);
        require(block.timestamp > unresolved_545599ff);
        require(!unresolved_67de81e8 < 0x0ad78ebc5ac6200000);
        unresolved_6eabcd69 = 0x0100 | (uint248(unresolved_6eabcd69));
        emit Event_8c9a4f13(address(unresolved_664a1ad6), address(this).balance);
        (bool success, bytes memory ret0) = address(unresolved_664a1ad6).transfer(address(this).balance);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0xa4c89322
    /// @custom:signature   Unresolved_a4c89322(uint256 arg0) public pure
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a4c89322(uint256 arg0) public pure {
        require(!0x01f4);
        require(!0x01f4);
        require(0x0de0b6b3a7640000 > 0);
        if (0x0de0b6b3a7640000) {
            require(0x0de0b6b3a7640000);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x1e8480);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x07a120);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x0186a0);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x61a8);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x2710);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x1388);
        }
        require(0x01f4);
        require(((arg0 * 0x01f4) / 0x01f4) == arg0);
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_dc39d06d(address arg0, uint256 arg1) public returns (bool) {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        uint256 var_a = 0;
        address var_c = address(unresolved_8da5cb5b);
        uint256 var_d = arg1;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0xa82776dd
    /// @custom:signature   Unresolved_a82776dd(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a82776dd(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0x63981b33
    /// @custom:signature   Unresolved_63981b33(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_63981b33(address arg0) public returns (bool) {
        require(!bytes1(store_b));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_7af327a0 = (uint96(unresolved_7af327a0)) | (address(arg0));
        return 0x01;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   Unresolved_79ba5097() public returns (bool)
    function Unresolved_79ba5097() public returns (bool) {
        require(!bytes1(store_b));
        require(address(unresolved_6eabcd69 / 0x010000) == (address(msg.sender)));
        emit Event_2748503f(address(unresolved_8da5cb5b), address(unresolved_6eabcd69 / 0x010000));
        unresolved_8da5cb5b = (uint96(unresolved_8da5cb5b)) | (address(unresolved_6eabcd69 / 0x010000));
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(store_b));
        require(bytes1(unresolved_6eabcd69 / 0x0100));
        var_a = address(arg0);
        storage_map_e[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xfa89401a
    /// @custom:signature   Unresolved_fa89401a(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fa89401a(address arg0) public returns (bool) {
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(!bytes1(unresolved_6eabcd69));
        require(!block.timestamp > unresolved_545599ff);
        require(block.timestamp > unresolved_545599ff);
        var_a = address(arg0);
        require(!storage_map_e[var_a] > storage_map_e[var_a]);
        emit Event_ddf252ad(address(arg0), address(unresolved_664a1ad6), storage_map_e[var_a]);
        require(storage_map_e[var_a]);
        var_a = address(arg0);
        require(!storage_map_e[var_a] > storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = storage_map_e[var_a] - storage_map_e[var_a];
        var_a = address(unresolved_664a1ad6);
        require(!(storage_map_e[var_a] + storage_map_e[var_a]) < storage_map_e[var_a]);
        var_a = address(unresolved_664a1ad6);
        storage_map_e[var_a] = storage_map_e[var_a] + storage_map_e[var_a];
        var_a = address(arg0);
        storage_map_e[var_a] = 0;
        storage_map_e[var_a] = uint248(storage_map_e[var_a]);
        emit Event_d7dee270(address(arg0), storage_map_e[var_a]);
        require(!storage_map_e[var_a] > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_e[var_a]);
        store_b = uint248(store_b);
        return 0x01;
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public returns (bool) {
        require(!bytes1(store_b));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        emit Event_bc48fdad(address(arg0));
        unresolved_6eabcd69 = (uint96(unresolved_6eabcd69)) | (0x010000 * (address(arg0)));
        return 0x01;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(bytes1(unresolved_6eabcd69 / 0x0100));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_e[var_a]);
        uint256 var_c = arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        require(arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_e[var_a]) < storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = var_c + storage_map_e[var_a];
        require(!(address(unresolved_7af327a0)) == (address(arg0)));
        store_b = uint248(store_b);
        return 0x01;
        uint256 var_d = 0;
        address var_e = address(msg.sender);
        uint256 var_f = arg1;
        require(address(unresolved_7af327a0).code.length);
        (bool success, bytes memory ret0) = address(unresolved_7af327a0).{ gas: gasleft() - 0x02c6, value: var_d ether }Unresolved_25fda176(var_e, var_f); // call
        require(var_g.length);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_e[var_a];
    }
    
    /// @custom:selector    0x35a063b4
    /// @custom:signature   Unresolved_35a063b4() public returns (bool)
    function Unresolved_35a063b4() public returns (bool) {
        require(!bytes1(store_b));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(!bytes1(unresolved_6eabcd69 / 0x0100));
        unresolved_6eabcd69 = uint248(unresolved_6eabcd69);
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_e[var_a];
    }
    
    /// @custom:selector    0x8bace235
    /// @custom:signature   Unresolved_8bace235(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_8bace235(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_k[var_b]));
    }
    
    /// @custom:selector    0xbcecf667
    /// @custom:signature   Unresolved_bcecf667(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_bcecf667(uint256 arg0) public pure returns (uint256) {
        require(!arg0);
        require(arg0);
        require(((0x0de0b6b3a7640000 * arg0) / arg0) == 0x0de0b6b3a7640000);
        require(0x01f4 > 0);
        require(0x01f4);
        return (0x0de0b6b3a7640000 * arg0) / 0x01f4;
        require(!arg0);
    }
}