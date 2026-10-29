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
    string public constant unresolved_06fdde03 = "COINDOGS";
    uint256 public constant unresolved_2ff2e9dc = 25000000;
    string public constant unresolved_95d89b41 = "DOG";
    uint256 public constant unresolved_a3e67610 = 1022232181175782519422449959246353529728626391810;
    
    uint256 public unresolved_518ab2a8;
    uint256 public unresolved_4042b66f;
    uint256 public unresolved_78e97925;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public unresolved_0200b10d;
    bool public unresolved_7b352962;
    uint256 public unresolved_18160ddd;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_a035b1fe;
    uint256 public unresolved_787e9137;
    
    event Event_ddf252ad();
    event Event_8c5be1e5();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public view {
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        address var_a = msg.sender;
        require(arg1 > storage_map_b[var_a]);
        require(!arg1 > storage_map_b[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        emit Event_ddf252ad(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   Unresolved_79cc6790(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79cc6790(address arg0, uint256 arg1) public {
        var_a = msg.sender;
        require(!arg1 > storage_map_b[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!arg1 > storage_map_b[var_a]);
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   Unresolved_66188463(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_66188463(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = 0;
        var_a = address(arg0);
        emit Event_8c5be1e5(msg.sender, address(arg0), storage_map_b[var_a]);
        return 0x01;
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        emit Event_8c5be1e5(msg.sender, address(arg0), storage_map_b[var_a]);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(address(arg1));
        address var_a = address(arg0);
        require(arg2 > storage_map_b[var_a]);
        require(!arg2 > storage_map_b[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = arg2 + storage_map_b[var_a];
        var_a = msg.sender;
        require(!arg2 > storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x07da68f5
    /// @custom:signature   Unresolved_07da68f5() public returns (bool)
    function Unresolved_07da68f5() public returns (bool) {
        if (msg.sender == (address(unresolved_8da5cb5b))) {
            unresolved_7b352962 = 0x01 | (uint248(unresolved_7b352962));
            return 0x01;
        }
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   Unresolved_3ccfd60b() public returns (bool)
    function Unresolved_3ccfd60b() public returns (bool) {
        if (msg.sender == (address(unresolved_8da5cb5b))) {
            (bool success, bytes memory ret0) = address(0xb30e79f1808fc364432fa4c73b7e0a5ba8c8fb02).transfer(unresolved_0200b10d);
            return 0;
            unresolved_0200b10d = 0;
            return 0x01;
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(!address(arg0));
        unresolved_8da5cb5b = (uint96(unresolved_8da5cb5b)) | (address(arg0));
    }
    
    /// @custom:selector    0xa2b40d19
    /// @custom:signature   Unresolved_a2b40d19(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a2b40d19(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_a035b1fe = arg0;
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!(arg1 + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        emit Event_8c5be1e5(msg.sender, address(arg0), arg1 + storage_map_b[var_a]);
        return 0x01;
    }
}