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
    mapping(bytes32 => bytes32) storage_map_h;
    bool public unresolved_8f32d59b;
    uint256 public unresolved_2c4e722e;
    uint256 public unresolved_8ac2c680;
    uint256 public unresolved_5216aeec;
    address public unresolved_7ab503db;
    bytes32 store_a;
    uint256 public unresolved_c1a816ce;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public unresolved_313ce567;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_7f084848;
    bytes32 store_n;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Event_8c5be1e5();
    event Event_3bd0807d();
    event Event_1db23cf5();
    event Event_ddf252ad();
    event Event_8be0079c();
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   Unresolved_06fdde03() public view returns (string memory)
    function Unresolved_06fdde03() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
            if (0x1f < (store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                var_c = 0x0a;
                if ((var_a + 0x20) + (store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x39509351
    /// @custom:signature   Unresolved_39509351(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_39509351(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!((arg1 + storage_map_d[var_a]) < storage_map_d[var_a]), "SafeMath: addition overflow");
        require(!(!address(msg.sender)), "ERC20: approve to the zero address");
        require(!(!address(arg0)), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1 + storage_map_d[var_a]);
        return 0x01;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!(!address(msg.sender)), "SafeMath: subtraction overflow");
        require(!(!address(arg0)), "SafeMath: subtraction overflow");
        address var_a = address(msg.sender);
        require(!(arg1 > storage_map_d[var_a]), "SafeMath: subtraction overflow");
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        require(!((arg1 + storage_map_d[var_a]) < storage_map_d[var_a]), "SafeMath: addition overflow");
        var_a = address(arg0);
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public {
        require(unresolved_2c4e722e > 0, "");
        require(unresolved_2c4e722e, "");
        require(!(!arg0 / unresolved_2c4e722e), "");
        require(!(!arg0 / unresolved_2c4e722e), "");
        require((0x02 * (arg0 / unresolved_2c4e722e)) / (arg0 / unresolved_2c4e722e) == 0x02, "");
        require(!((0x02 * (arg0 / unresolved_2c4e722e)) > unresolved_7f084848), "");
        address var_d = address(msg.sender);
        require(!(storage_map_h[var_d] < arg0), "");
        (bool success, bytes memory ret0) = address(msg.sender).transfer(0x02 * (arg0 / unresolved_2c4e722e));
        require(!((0x02 * (arg0 / unresolved_2c4e722e)) > unresolved_7f084848), "SafeMath: subtraction overflow");
        unresolved_7f084848 = unresolved_7f084848 - (0x02 * (arg0 / unresolved_2c4e722e));
        require(address(msg.sender));
        var_d = address(msg.sender);
        require(!arg0 > storage_map_h[var_d]);
        require(!(arg0 > unresolved_18160ddd), "SafeMath: subtraction overflow");
    }
    
    /// @custom:selector    0xa457c2d7
    /// @custom:signature   Unresolved_a457c2d7(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a457c2d7(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!(arg1 > storage_map_d[var_a]), "SafeMath: subtraction overflow");
        require(!(!address(msg.sender)), "ERC20: approve to the zero address");
        require(!(!address(arg0)), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_d[var_a] - arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public {
        require(!(!address(arg0)), "SafeMath: subtraction overflow");
        require(!(!address(arg1)), "SafeMath: subtraction overflow");
        address var_a = address(arg0);
        require(!(arg2 > storage_map_d[var_a]), "SafeMath: subtraction overflow");
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        require(!((arg2 + storage_map_d[var_a]) < storage_map_d[var_a]), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xf4027274
    /// @custom:signature   Unresolved_f4027274(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f4027274(address arg0) public {
        require(!(!msg.sender == (address(unresolved_8f32d59b))), "Ownable: caller is not the owner");
        unresolved_7ab503db = (address(arg0)) | (uint96(unresolved_7ab503db));
    }
    
    /// @custom:selector    0xd0febe4c
    /// @custom:signature   Unresolved_d0febe4c() public view
    function Unresolved_d0febe4c() public view {
        require(msg.value > unresolved_8ac2c680, "SafeMath: multiplication overflow");
        require(msg.value, "SafeMath: multiplication overflow");
        require(msg.value, "SafeMath: multiplication overflow");
        require(((unresolved_2c4e722e * msg.value) / msg.value) == unresolved_2c4e722e, "SafeMath: multiplication overflow");
        require(!(!address(msg.sender)), "SafeMath: addition overflow");
        require(!(((unresolved_2c4e722e * msg.value) + unresolved_18160ddd) < unresolved_18160ddd), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   Unresolved_95d89b41() public view returns (string memory)
    function Unresolved_95d89b41() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_n & (((!bytes1(store_n)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) + 0x1f) / 0x20)));
        if (!(store_n & (((!store_n) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
            if (0x1f < (store_n & (((!store_n) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                var_c = 0x0b;
                if ((var_a + 0x20) + (store_n & (((!store_n) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x365a5306
    /// @custom:signature   Unresolved_365a5306(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_365a5306(uint256 arg0) public {
        require(msg.sender == (address(unresolved_7ab503db)), "");
        require(!(arg0 > unresolved_c1a816ce), "");
        (bool success, bytes memory ret0) = address(unresolved_7ab503db).transfer(arg0);
        require(!(arg0 > unresolved_c1a816ce), "SafeMath: subtraction overflow");
        unresolved_c1a816ce = unresolved_c1a816ce - arg0;
        emit Event_1db23cf5(address(unresolved_7ab503db), arg0);
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   Unresolved_715018a6() public
    function Unresolved_715018a6() public {
        require(!(!msg.sender == (address(unresolved_8f32d59b))), "Ownable: caller is not the owner");
        emit Event_8be0079c(address(unresolved_8f32d59b), 0);
        unresolved_8f32d59b = uint96(unresolved_8f32d59b);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!(!address(msg.sender)), "ERC20: approve to the zero address");
        require(!(!address(arg0)), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(!(!msg.sender == (address(unresolved_8f32d59b))), "Ownable: caller is not the owner");
        require(!(!address(arg0)), "Ownable: new owner is the zero address");
        emit Event_8be0079c(address(unresolved_8f32d59b), address(arg0));
        unresolved_8f32d59b = (address(arg0)) | (uint96(unresolved_8f32d59b));
    }
    
    /// @custom:selector    0x2baabddf
    /// @custom:signature   Unresolved_2baabddf() public payable
    function Unresolved_2baabddf() public payable {
        unresolved_7f084848 = msg.value + unresolved_7f084848;
        emit Event_3bd0807d(msg.sender, msg.value);
    }
}