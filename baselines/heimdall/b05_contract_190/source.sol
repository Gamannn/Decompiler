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
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    bool public unresolved_238dafe0;
    address public unresolved_02d05d3f;
    bytes public unresolved_77d56a04;
    uint256 public unresolved_9003adfe;
    uint32 public unresolved_c24e1fc1;
    
    event Event_ed7a144f();
    event Event_1cbc5ab1();
    
    /// @custom:selector    0xbd8caabf
    /// @custom:signature   Unresolved_bd8caabf(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_bd8caabf(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        unresolved_77d56a04 = arg0;
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        unresolved_77d56a04 = arg0;
    }
    
    /// @custom:selector    0xa3907d71
    /// @custom:signature   Unresolved_a3907d71() public
    function Unresolved_a3907d71() public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        unresolved_238dafe0 = (0x01 * 0x01) | (uint248(unresolved_238dafe0));
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        unresolved_238dafe0 = (0x01 * 0x01) | (uint248(unresolved_238dafe0));
    }
    
    /// @custom:selector    0x3bed33ce
    /// @custom:signature   Unresolved_3bed33ce(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_3bed33ce(uint256 arg0) public {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0x2f2770db
    /// @custom:signature   Unresolved_2f2770db() public
    function Unresolved_2f2770db() public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        unresolved_238dafe0 = (0 * 0x01) | (uint248(unresolved_238dafe0));
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        unresolved_238dafe0 = (0 * 0x01) | (uint248(unresolved_238dafe0));
    }
    
    /// @custom:selector    0xeff841d1
    /// @custom:signature   Unresolved_eff841d1(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_eff841d1(uint32 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(!arg0 > 0);
        require(!arg0 > 0x0f4240);
        unresolved_c24e1fc1 = (uint32(arg0) * 0x010000000000000000000000000000000000000000) | (uint224(unresolved_c24e1fc1));
        require(arg0 > 0);
        unresolved_c24e1fc1 = (uint32(arg0) * 0x010000000000000000000000000000000000000000) | (uint224(unresolved_c24e1fc1));
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x98ea5fca
    /// @custom:signature   Unresolved_98ea5fca() public view
    function Unresolved_98ea5fca() public view {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xd79875eb
    /// @custom:signature   Unresolved_d79875eb(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_d79875eb(uint256 arg0, uint256 arg1) public {
        address var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_18160ddd(var_b); // call
        require(!ret0.length < 0x20);
        require(uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(unresolved_c24e1fc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_c24e1fc1 / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(unresolved_238dafe0 / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < arg1);
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        var_b = address(msg.sender);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(0x0f4240);
        unresolved_9003adfe = unresolved_9003adfe + ((var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000)) / 0x0f4240);
        emit Event_ed7a144f(address(msg.sender), arg0, var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
    }
    
    /// @custom:selector    0x8f4ffcb1
    /// @custom:signature   Unresolved_8f4ffcb1(address arg0, uint256 arg1, address arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_8f4ffcb1(address arg0, uint256 arg1, address arg2, uint256 arg3) public {
        address var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_18160ddd(var_b); // call
        require(!ret0.length < 0x20);
        require(uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(unresolved_c24e1fc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_c24e1fc1 / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(unresolved_238dafe0 / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < 0);
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        var_b = address(arg0);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(0x0f4240);
        unresolved_9003adfe = unresolved_9003adfe + ((var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000)) / 0x0f4240);
        emit Event_ed7a144f(address(arg0), arg1, var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        (bool success, bytes memory ret0) = address(arg0).transfer(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
    }
    
    /// @custom:selector    0xdd49756e
    /// @custom:signature   Unresolved_dd49756e(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_dd49756e(uint256 arg0) public {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        address var_b = address(msg.sender);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   Unresolved_429b62e5(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_429b62e5(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_g[var_b] / 0x01));
    }
    
    /// @custom:selector    0xfa62a1ff
    /// @custom:signature   Unresolved_fa62a1ff(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fa62a1ff(address arg0) public {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = (0 * 0x01) | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   Unresolved_a6f9dae1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_a6f9dae1(address arg0) public {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        unresolved_02d05d3f = (address(arg0) * 0x01) | (uint96(unresolved_02d05d3f));
    }
    
    /// @custom:selector    0xd96a094a
    /// @custom:signature   Unresolved_d96a094a(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d96a094a(uint256 arg0) public payable {
        address var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_18160ddd(var_b); // call
        require(!ret0.length < 0x20);
        require(uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(unresolved_c24e1fc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_c24e1fc1 / 0x01).{ value: 0 ether }Unresolved_29a00e7c(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(unresolved_238dafe0 / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < arg0);
        var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!var_c.length < (var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)));
        require(0x0f4240);
        unresolved_9003adfe = unresolved_9003adfe + ((msg.value * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
        emit Event_1cbc5ab1(address(msg.sender), msg.value, var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        var_b = address(msg.sender);
        var_d = var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_a9059cbb(var_b, var_d); // call
    }
    
    /// @custom:selector    0x35bb3e16
    /// @custom:signature   Unresolved_35bb3e16(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_35bb3e16(address arg0) public {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_a[var_a] = (0x01 * 0x01) | (uint248(storage_map_a[var_a]));
    }
    
    /// @custom:selector    0xf8eb5fc5
    /// @custom:signature   Unresolved_f8eb5fc5(uint256 arg0) public returns (uint32)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f8eb5fc5(uint256 arg0) public returns (uint32) {
        address var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_18160ddd(var_b); // call
        require(!ret0.length < 0x20);
        require(uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(unresolved_c24e1fc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_c24e1fc1 / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        return var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
        return address(this).balance;
    }
    
    /// @custom:selector    0xcee96f49
    /// @custom:signature   Unresolved_cee96f49(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_cee96f49(uint32 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        require(arg0 > 0);
        unresolved_c24e1fc1 = (uint32(arg0) * 0x0100000000000000000000000000000000000000000000000000000000) | (uint224(unresolved_c24e1fc1));
    }
    
    /// @custom:selector    0x315a095d
    /// @custom:signature   Unresolved_315a095d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_315a095d(uint256 arg0) public {
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        address var_b = address(msg.sender);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
    }
    
    /// @custom:selector    0x69fe0e2d
    /// @custom:signature   Unresolved_69fe0e2d(uint32 arg0) public
    /// @param              arg0 ["uint32", "bytes4", "int32"]
    function Unresolved_69fe0e2d(uint32 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        require(arg0 < 0);
        require(!arg0 < 0);
        unresolved_c24e1fc1 = (uint32(arg0) * 0x01000000000000000000000000000000000000000000000000) | (uint224(unresolved_c24e1fc1));
    }
    
    /// @custom:selector    0x63f8a211
    /// @custom:signature   Unresolved_63f8a211(uint256 arg0, uint256 arg1, address arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_63f8a211(uint256 arg0, uint256 arg1, address arg2) public {
        address var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_18160ddd(var_b); // call
        require(!ret0.length < 0x20);
        require(uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(unresolved_c24e1fc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_c24e1fc1 / 0x01).{ value: 0 ether }Unresolved_49f9b0f7(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        require(bytes1(unresolved_238dafe0 / 0x01));
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) < arg1);
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > (address(this).balance));
        var_b = address(arg2);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        require(0x0f4240);
        unresolved_9003adfe = unresolved_9003adfe + ((var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000)) / 0x0f4240);
        emit Event_ed7a144f(address(arg2), arg0, var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
        (bool success, bytes memory ret0) = address(arg2).transfer(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240));
    }
    
    /// @custom:selector    0xb9c8464d
    /// @custom:signature   Unresolved_b9c8464d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_b9c8464d(uint256 arg0) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_a[var_a] / 0x01));
        require(address(unresolved_02d05d3f / 0x01) == (address(msg.sender)));
        require(!arg0 > unresolved_9003adfe);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0xc59d5633
    /// @custom:signature   Unresolved_c59d5633(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c59d5633(uint256 arg0) public returns (uint256) {
        address var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_18160ddd(var_b); // call
        require(!ret0.length < 0x20);
        require(uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000));
        var_b = (var_c.length / (uint32(unresolved_c24e1fc1 / 0x0100000000000000000000000000000000000000000000000000000000))) - var_c.length;
        require(address(unresolved_c24e1fc1 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_c24e1fc1 / 0x01).{ value: 0 ether }Unresolved_29a00e7c(var_b); // call
        require(!ret0.length < 0x20);
        require(0x0f4240);
        var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        require(!(var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240)) > var_c.length);
        var_b = address(this);
        require(address(unresolved_238dafe0 / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(unresolved_238dafe0 / 0x0100).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
        return var_c.length - ((var_c.length * (uint32(unresolved_c24e1fc1 / 0x01000000000000000000000000000000000000000000000000))) / 0x0f4240);
    }
}