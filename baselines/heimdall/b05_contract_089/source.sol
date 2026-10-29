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
    address public unresolved_8da5cb5b;
    address public unresolved_bc8802a2;
    uint256 store_b;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 store_f;
    
    event Event_df8a8305();
    event Event_bc1292d8();
    event Event_173ec703();
    event Event_e4887440();
    event Event_568b4ce4();
    
    /// @custom:selector    0x17299c04
    /// @custom:signature   Unresolved_17299c04(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_17299c04(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        store_b = arg0;
        emit Event_bc1292d8(arg0);
    }
    
    /// @custom:selector    0xa20dd43b
    /// @custom:signature   Unresolved_a20dd43b(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a20dd43b(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xa829c3d1
    /// @custom:signature   Unresolved_a829c3d1(uint256 arg0, uint256 arg1) public payable returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a829c3d1(uint256 arg0, uint256 arg1) public payable returns (bool) {
        uint256 var_a = arg0;
        require(0 < storage_map_d[var_a]);
        var_a = arg0;
        require(storage_map_d[var_a] > 0);
        var_a = arg0;
        storage_map_d[var_a] = msg.value + storage_map_d[var_a];
        require((msg.value + storage_map_d[var_a]) < storage_map_d[var_a]);
        uint256 var_d = arg0;
        require(address(unresolved_bc8802a2).code.length);
        (bool success, bytes memory ret0) = address(unresolved_bc8802a2).{ value: 0 ether }Unresolved_7f8d429e(var_d); // call
        require(!(ret0.length < 0x20), "The question must not have been finalized");
        require(!var_e.length, "The question must not have been finalized");
        emit Event_df8a8305(arg0, msg.value, msg.sender, storage_map_d[var_a] - (msg.value + storage_map_d[var_a]));
        return 0;
        var_d = arg0;
        address var_h = msg.sender;
        uint256 var_i = arg1;
        require(address(unresolved_bc8802a2).code.length);
        (bool success, bytes memory ret0) = address(unresolved_bc8802a2).{ value: 0 ether }Unresolved_f6a94ecb(var_d, var_h, var_i); // call
        emit Event_df8a8305(arg0, msg.value, msg.sender, 0);
        return 0x01;
    }
    
    /// @custom:selector    0x392f37e9
    /// @custom:signature   Unresolved_392f37e9() public view returns (bytes memory)
    function Unresolved_392f37e9() public view returns (bytes memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_f)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_f)))) / 0x02) {
            if (0x1f < (store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_f))) / 0x02)) {
                var_c = 0x05;
                if ((var_a + 0x20) + (store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_f))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4df6ca2a
    /// @custom:signature   Unresolved_4df6ca2a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4df6ca2a(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        uint256 var_b = arg0;
        require(address(unresolved_bc8802a2).code.length);
        (bool success, bytes memory ret0) = address(unresolved_bc8802a2).{ value: 0 ether }Unresolved_4df6ca2a(var_b); // call
        emit Event_173ec703(arg0);
    }
    
    /// @custom:selector    0x79ca21a2
    /// @custom:signature   Unresolved_79ca21a2(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_79ca21a2(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_bc8802a2 = (address(arg0)) | (uint96(unresolved_bc8802a2));
        emit Event_568b4ce4(address(arg0));
    }
    
    /// @custom:selector    0xdad901be
    /// @custom:signature   Unresolved_dad901be() public
    function Unresolved_dad901be() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(address(unresolved_bc8802a2 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_bc8802a2 / 0x01).{ value: 0 ether }Unresolved_3ccfd60b(var_b); // call
    }
    
    /// @custom:selector    0x51cff8d9
    /// @custom:signature   Unresolved_51cff8d9(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_51cff8d9(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xd821f81a
    /// @custom:signature   Unresolved_d821f81a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d821f81a(uint256 arg0) public {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        require(msg.sender == (address(unresolved_8da5cb5b)));
        var_d = 0x05;
        if (0x1f < var_a.length) {
            store_f = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!store_f)) - 0x01) & (store_f) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xfe92049d
    /// @custom:signature   Unresolved_fe92049d(uint256 arg0, uint256 arg1, address arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fe92049d(uint256 arg0, uint256 arg1, address arg2) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        uint256 var_a = arg0;
        storage_map_d[var_a] = 0;
        uint256 var_d = arg0;
        require(address(unresolved_bc8802a2).code.length);
        (bool success, bytes memory ret0) = address(unresolved_bc8802a2).{ value: storage_map_d[var_a] ether }Unresolved_fe92049d(var_d); // call
    }
    
    /// @custom:selector    0x4381a07b
    /// @custom:signature   Unresolved_4381a07b(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4381a07b(uint256 arg0, uint256 arg1) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        uint256 var_a = arg0;
        storage_map_d[var_a] = arg1;
        emit Event_e4887440(arg0, arg1);
    }
    
    /// @custom:selector    0xa22352e2
    /// @custom:signature   Unresolved_a22352e2(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a22352e2(uint256 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        if (0 < storage_map_d[var_a]) {
            var_a = arg0;
            return storage_map_d[var_a];
            return store_b;
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
}