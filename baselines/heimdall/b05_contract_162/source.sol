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
    bool public unresolved_313ce567;
    mapping(bytes32 => bytes32) storage_map_h;
    mapping(bytes32 => bytes32) storage_map_e;
    string public unresolved_06fdde03;
    bytes32 store_c;
    uint256 public unresolved_a6f2ae3a;
    mapping(bytes32 => bytes32) storage_map_i;
    string public unresolved_95d89b41;
    uint256 public unresolved_18160ddd;
    address public unresolved_8da5cb5b;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Event_ddf252ad();
    event Event_48335238();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        require(!bytes1(store_c / 0x01));
        require(!(address(arg0)) == 0);
        require(!arg1 < 0);
        var_a = address(msg.sender);
        require(!storage_map_d[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_d[var_a] + arg1) > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        var_a = address(msg.sender);
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + storage_map_d[var_a]));
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        var_d = address(arg0);
        storage_map_e[var_d] = arg1;
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x03d258c4
    /// @custom:signature   Unresolved_03d258c4(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_03d258c4(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_a6f2ae3a = arg0;
    }
    
    /// @custom:selector    0x9dbf0087
    /// @custom:signature   Unresolved_9dbf0087(uint256 arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_9dbf0087(uint256 arg0, uint256 arg1, uint256 arg2) public {
        var_c = msg.data[36:36];
        unresolved_18160ddd = 0x174876e800;
        address var_e = address(msg.sender);
        var_f = 0x01;
        storage_map_h[var_e] = unresolved_18160ddd;
        var_a = var_a + 0x40;
        var_e = 0x04;
        if (0x1f < var_a.length) {
            unresolved_06fdde03 = var_f + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!(keccak256(var_e) + ((0x1f + (((0x0100 * (!unresolved_06fdde03)) - 0x01) & (unresolved_06fdde03) / 0x02)) / 0x20)) > keccak256(var_e)) {
                }
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    storage_map_h[var_e] = var_c;
                    if (!((0x20 + var_a) + var_a.length) > (0x20 + (0x20 + var_a))) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg0);
        require(!bytes1(storage_map_d[var_a] / 0x01));
        require(!bytes1(store_c / 0x01));
        require(!(address(arg1)) == 0);
        require(!arg2 < 0);
        var_a = address(arg0);
        require(!storage_map_d[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_d[var_a] + arg2) > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        storage_map_d[var_a] = storage_map_d[var_a] + arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        var_a = address(arg0);
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + storage_map_d[var_a]));
        return 0x01;
    }
    
    /// @custom:selector    0xe724529c
    /// @custom:signature   Unresolved_e724529c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e724529c(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(arg0);
        storage_map_d[var_a] = (arg1 * 0x01) | (uint248(storage_map_d[var_a]));
        emit Event_48335238(address(arg0), arg1);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x6690f30b
    /// @custom:signature   Unresolved_6690f30b(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6690f30b(uint256 arg0) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        var_d = 0x04;
        if (0x1f < var_a.length) {
            unresolved_06fdde03 = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_06fdde03)) - 0x01) & (unresolved_06fdde03) / 0x02)) / 0x20)) > keccak256(var_d)) {
                        storage_map_e[var_d] = 0;
                        if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_06fdde03)) - 0x01) & (unresolved_06fdde03) / 0x02)) / 0x20)) > (0x01 + keccak256(var_d))) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x07da68f5
    /// @custom:signature   Unresolved_07da68f5() public
    function Unresolved_07da68f5() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        store_c = (0x01 * 0x01) | (uint248(store_c));
    }
    
    /// @custom:selector    0x7c6ac2af
    /// @custom:signature   Unresolved_7c6ac2af(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7c6ac2af(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        address var_a = address(this);
        require(!storage_map_d[var_a] < arg0);
        var_a = address(this);
        storage_map_d[var_a] = storage_map_d[var_a] - arg0;
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] + arg0;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x7c524b2e
    /// @custom:signature   Unresolved_7c524b2e(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7c524b2e(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        store_c = (arg0 * 0x0100) | (uint248(store_c));
    }
    
    /// @custom:selector    0xf3ea4c68
    /// @custom:signature   Unresolved_f3ea4c68(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f3ea4c68(uint256 arg0) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg0)) / 0x20) * 0x20));
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        var_d = 0x05;
        if (0x1f < var_a.length) {
            unresolved_95d89b41 = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((0x20 + var_a) + var_a.length) > (0x20 + var_a)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!unresolved_95d89b41)) - 0x01) & (unresolved_95d89b41) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   Unresolved_b414d4b6(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b414d4b6(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_i[var_b] / 0x01));
    }
    
    /// @custom:selector    0xd73b3a67
    /// @custom:signature   Unresolved_d73b3a67(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d73b3a67(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0xbe9a6555
    /// @custom:signature   Unresolved_be9a6555() public
    function Unresolved_be9a6555() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        store_c = (0 * 0x01) | (uint248(store_c));
    }
}