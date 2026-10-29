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
    uint256 public constant unresolved_02d05d3f = 263644063236429611827333331426871782442783663468;
    uint256 public constant unresolved_2a2fbd4b = 20000000000000000000;
    
    bool public unresolved_ea083b86;
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 public unresolved_c42bb1e4;
    uint256 public unresolved_8e29d149;
    address public unresolved_6ad1fe02;
    uint256 public unresolved_2ad9527e;
    uint256 public unresolved_b4eecb54;
    uint256 public unresolved_bca58da8;
    uint256 public unresolved_fe2644c6;
    mapping(bytes32 => bytes32) storage_map_k;
    bool public unresolved_c659dceb;
    
    
    /// @custom:selector    0x9583102a
    /// @custom:signature   Unresolved_9583102a(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_9583102a(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] < arg1);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0x2d48bcec
    /// @custom:signature   Unresolved_2d48bcec(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_2d48bcec(address arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        require(!block.number < unresolved_8e29d149);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        var_a = 0;
        var_c = address(msg.sender);
        uint256 var_d = var_e.length;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0x1f960571
    /// @custom:signature   Unresolved_1f960571(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1f960571(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x9eddfb1b
    /// @custom:signature   Unresolved_9eddfb1b(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_9eddfb1b(uint256 arg0) public {
        require(arg0 > unresolved_bca58da8);
        unresolved_bca58da8 = arg0;
    }
    
    /// @custom:selector    0xf3c7e538
    /// @custom:signature   Unresolved_f3c7e538(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f3c7e538(address arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        unresolved_c659dceb = (address(arg0) * 0x01) | (uint96(unresolved_c659dceb));
    }
    
    /// @custom:selector    0x2dbd606e
    /// @custom:signature   Unresolved_2dbd606e(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_2dbd606e(address arg0, uint256 arg1) public {
        require(uint256(keccak256(var_b)) == (uint256(unresolved_b4eecb54)));
        require(uint256(keccak256(var_b)) == (uint256(unresolved_b4eecb54)));
        require(block.number > unresolved_bca58da8);
        unresolved_6ad1fe02 = (address(arg0) * 0x01) | (uint96(unresolved_6ad1fe02));
    }
    
    /// @custom:selector    0x81702c34
    /// @custom:signature   Unresolved_81702c34() public
    function Unresolved_81702c34() public {
        require(address(this).balance > 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x263c493a
    /// @custom:signature   Unresolved_263c493a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_263c493a(uint256 arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        unresolved_ea083b86 = (arg0 * 0x0100) | (uint248(unresolved_ea083b86));
    }
    
    /// @custom:selector    0xfcfdbc23
    /// @custom:signature   Unresolved_fcfdbc23(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_fcfdbc23(address arg0) public {
        require(bytes1(unresolved_ea083b86 / 0x01));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(!var_e.length == 0);
        require(unresolved_c42bb1e4);
        var_f = address(msg.sender);
        unresolved_c42bb1e4 = unresolved_c42bb1e4 - storage_map_k[var_f];
        var_f = address(msg.sender);
        storage_map_k[var_f] = 0;
        require(0x64);
        var_c = address(msg.sender);
        address var_d = ((storage_map_k[var_f] * var_e.length) / unresolved_c42bb1e4) - (((storage_map_k[var_f] * var_e.length) / unresolved_c42bb1e4) / 0x64);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: storage_map_k[var_f] ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
        var_c = address(unresolved_c659dceb / 0x01);
        var_d = ((storage_map_k[var_f] * var_e.length) / unresolved_c42bb1e4) / 0x64;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: storage_map_k[var_f] ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x59e05c5f
    /// @custom:signature   Unresolved_59e05c5f(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_59e05c5f(uint256 arg0) public {
        require(arg0 > unresolved_8e29d149);
        unresolved_8e29d149 = arg0;
    }
    
    /// @custom:selector    0x6127cfd9
    /// @custom:signature   Unresolved_6127cfd9() public
    function Unresolved_6127cfd9() public {
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xebdfe5ad
    /// @custom:signature   Unresolved_ebdfe5ad(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ebdfe5ad(uint256 arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        unresolved_c659dceb = (arg0 * 0x010000000000000000000000000000000000000000) | (uint248(unresolved_c659dceb));
    }
    
    /// @custom:selector    0x0732717d
    /// @custom:signature   Unresolved_0732717d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_0732717d(uint256 arg0) public {
        require(address(this).balance > 0x01158e460913d00000);
        require(!bytes1(unresolved_ea083b86 / 0x01));
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        unresolved_ea083b86 = (0x01 * 0x01) | (uint248(unresolved_ea083b86));
        require(0x64);
        unresolved_fe2644c6 = (address(this).balance) / 0x64;
        unresolved_c42bb1e4 = (address(this).balance) - unresolved_fe2644c6;
        (bool success, bytes memory ret0) = address(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c).transfer(unresolved_fe2644c6);
        (bool success, bytes memory ret0) = address(unresolved_6ad1fe02 / 0x01).transfer(unresolved_c42bb1e4);
    }
    
    /// @custom:selector    0xcb7c05e7
    /// @custom:signature   Unresolved_cb7c05e7() public payable
    function Unresolved_cb7c05e7() public payable {
        if (unresolved_c659dceb / 0x010000000000000000000000000000000000000000) {
            address var_a = address(msg.sender);
            storage_map_a[var_a] = storage_map_a[var_a] + msg.value;
        }
    }
}