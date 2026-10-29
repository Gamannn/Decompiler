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
    uint256 public unresolved_355274ea;
    mapping(bytes32 => bytes32) storage_map_h;
    bytes32 store_k;
    string public unresolved_06fdde03;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_78e97925;
    uint256 public unresolved_4042b66f;
    uint256 public unresolved_18160ddd;
    uint256 public unresolved_3197cbb6;
    uint256 public unresolved_a035b1fe;
    string public unresolved_95d89b41;
    bool public unresolved_5c975abb;
    
    event Event_6985a022();
    event Event_8c5be1e5();
    event Event_7805862f();
    event Event_63f32f63();
    event Event_ddf252ad();
    event Event_8be0079c();
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   Unresolved_83197ef0() public
    function Unresolved_83197ef0() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        selfdestruct(address(unresolved_8da5cb5b / 0x0100));
    }
    
    /// @custom:selector    0x4f73f1f8
    /// @custom:signature   Unresolved_4f73f1f8(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4f73f1f8(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        require(!(address(arg0)) == 0);
        require(!(address(this).balance) < arg1);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xec8ac4d8
    /// @custom:signature   Unresolved_ec8ac4d8(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_ec8ac4d8(address arg0) public view {
        require(!bytes1(unresolved_5c975abb / 0x01));
        require(!(address(arg0)) == 0);
        require(block.timestamp < unresolved_78e97925);
        require(!(unresolved_4042b66f + msg.value) < unresolved_4042b66f);
        require(block.timestamp < unresolved_78e97925);
        require(block.timestamp < unresolved_78e97925);
        require(!block.timestamp < unresolved_78e97925);
        require(unresolved_a035b1fe);
        require(msg.value == 0);
        require(!msg.value == 0);
        if (!(unresolved_4042b66f + msg.value) < unresolved_4042b66f) {
            require(!(unresolved_4042b66f + msg.value) < unresolved_4042b66f);
            require(block.timestamp > unresolved_3197cbb6);
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!bytes1(unresolved_5c975abb / 0x01));
        require(!(address(arg1)) == 0);
        var_a = address(msg.sender);
        var_a = address(arg0);
        require(!arg2 > storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = storage_map_h[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_h[var_a] + arg2) < storage_map_h[var_a]);
        var_a = address(arg1);
        storage_map_h[var_a] = storage_map_h[var_a] + arg2;
        require(!arg2 > storage_map_h[var_a]);
        var_a = address(msg.sender);
        storage_map_h[var_a] = storage_map_h[var_a] - arg2;
        emit Event_ddf252ad(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x6a5bbc1d
    /// @custom:signature   Unresolved_6a5bbc1d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6a5bbc1d(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        require(!(address(this).balance) < arg0);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x0100).transfer(arg0);
    }
    
    /// @custom:selector    0x40c10f19
    /// @custom:signature   Unresolved_40c10f19(address arg0, uint256 arg1) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_40c10f19(address arg0, uint256 arg1) public view {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        if (!(unresolved_18160ddd + arg1) < unresolved_18160ddd) {
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(unresolved_5c975abb / 0x01));
        require(arg1 == 0);
        var_a = address(arg0);
        require(storage_map_h[var_a] == 0);
        var_a = address(arg0);
        storage_map_h[var_a] = arg1;
        emit Event_8c5be1e5(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        unresolved_8da5cb5b = (address(arg0) * 0x0100) | (uint96(unresolved_8da5cb5b));
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x0100), address(arg0));
    }
    
    /// @custom:selector    0xf5074f41
    /// @custom:signature   Unresolved_f5074f41(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f5074f41(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        selfdestruct(address(arg0));
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d73dd623(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(unresolved_5c975abb / 0x01));
        var_a = address(arg0);
        if (!(storage_map_h[var_a] + arg1) < storage_map_h[var_a]) {
            var_a = address(arg0);
            storage_map_h[var_a] = storage_map_h[var_a] + arg1;
            var_a = address(arg0);
            emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_h[var_a]);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   Unresolved_8456cb59() public
    function Unresolved_8456cb59() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        require(!bytes1(unresolved_5c975abb / 0x01));
        unresolved_5c975abb = (0x01 * 0x01) | (uint248(unresolved_5c975abb));
        emit Event_6985a022();
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(unresolved_5c975abb / 0x01));
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_h[var_a]);
        var_a = address(msg.sender);
        storage_map_h[var_a] = storage_map_h[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_h[var_a] + arg1) < storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = storage_map_h[var_a] + arg1;
        emit Event_ddf252ad(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x800edb9d
    /// @custom:signature   Unresolved_800edb9d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_800edb9d(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        require(arg0 > 0);
        unresolved_355274ea = arg0;
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   Unresolved_66188463(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_66188463(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(unresolved_5c975abb / 0x01));
        var_a = address(arg0);
        require(!arg1 > storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = 0;
        var_a = address(arg0);
        emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_h[var_a]);
        return 0x01;
        require(!arg1 > storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = storage_map_h[var_a] - arg1;
        var_a = address(arg0);
        emit Event_8c5be1e5(address(msg.sender), address(arg0), storage_map_h[var_a]);
        return 0x01;
    }
    
    /// @custom:selector    0x17ffc320
    /// @custom:signature   Unresolved_17ffc320(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_17ffc320(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        store_k = var_e.length;
        var_a = 0;
        var_c = address(unresolved_8da5cb5b / 0x0100);
        var_d = store_k;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        store_k = 0;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_h[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_h[var_a];
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   Unresolved_3f4ba83a() public
    function Unresolved_3f4ba83a() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        require(bytes1(unresolved_5c975abb / 0x01));
        unresolved_5c975abb = (0 * 0x01) | (uint248(unresolved_5c975abb));
        emit Event_7805862f();
    }
    
    /// @custom:selector    0xa2b40d19
    /// @custom:signature   Unresolved_a2b40d19(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a2b40d19(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x0100)));
        unresolved_a035b1fe = arg0;
        emit Event_63f32f63(unresolved_a035b1fe);
    }
}