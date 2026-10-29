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
    uint256 public constant unresolved_ca0e2e20 = 1000;
    uint256 public constant unresolved_3acec15f = 1;
    
    uint256 public unresolved_e2b4ce97;
    bool public unresolved_f15ff455;
    bytes32 store_b;
    uint256 public unresolved_ac904c63;
    address public unresolved_7d73b231;
    address public unresolved_a036ba60;
    address public unresolved_420a83e7;
    address public unresolved_99a5e1d0;
    
    event Event_587b6068();
    event Event_dd9dfad7();
    event Event_c8a7b0bd();
    
    /// @custom:selector    0xd08b4ecc
    /// @custom:signature   Unresolved_d08b4ecc() public
    function Unresolved_d08b4ecc() public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x42719faa
    /// @custom:signature   Unresolved_42719faa(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_42719faa(address arg0) public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x0d42e82f
    /// @custom:signature   Unresolved_0d42e82f(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_0d42e82f(address arg0) public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x68ce74e7
    /// @custom:signature   Unresolved_68ce74e7(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_68ce74e7(uint256 arg0) public {
        require(msg.sender == (address(unresolved_f15ff455)), "the sender isn't the DAO");
        require(!(!0x01 > arg0), "licence amount out of range");
        require(!(arg0 > 0x03e8), "licence amount out of range");
        unresolved_ac904c63 = arg0;
        emit Event_587b6068(arg0);
        require(!(0x01 > arg0), "licence amount out of range");
        unresolved_ac904c63 = arg0;
        emit Event_587b6068(arg0);
    }
    
    /// @custom:selector    0x1b3c96b4
    /// @custom:signature   Unresolved_1b3c96b4(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_1b3c96b4(address arg0, uint256 arg1) public payable {
        require(!(address(unresolved_99a5e1d0) == (address(arg0))), "SafeMath: division by zero");
        require(arg1, "SafeMath: division by zero");
        require(arg1, "SafeMath: division by zero");
        require(((0x03e8 * arg1) / arg1) == 0x03e8, "SafeMath: division by zero");
        require((unresolved_ac904c63 + 0x03e8) > 0, "SafeMath: division by zero");
        require(unresolved_ac904c63 + 0x03e8, "SafeMath: subtraction overflow");
        require(!((0x03e8 * arg1) / (unresolved_ac904c63 + 0x03e8) > arg1), "SafeMath: subtraction overflow");
        require(!(address(arg0)), "SafeERC20: call to non-contract");
        uint256 var_a = 0x64 + (var_f - var_f);
        uint256 var_f = var_f + 0x84;
        require(!(!address(arg0).code.length), "SafeERC20: call to non-contract");
        var_j = 0x20;
        require(var_f.length < 0x20, "SafeERC20: low-level call failed");
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_00000000(var_j); // call
        require(ret0.length == 0, "SafeERC20: low-level call failed");
        require(!var_n, "SafeERC20: ERC20 operation did not succeed");
        require(!(var_n < 0x20), "SafeERC20: ERC20 operation did not succeed");
        require(var_a, "SafeERC20: ERC20 operation did not succeed");
        require(!(!address(arg0).code.length), "SafeERC20: call to non-contract");
        var_f = var_f + (uint248(ret0.length + 0x3f));
        require(!var_f.length, "SafeERC20: call to non-contract");
        var_f = var_f + 0x84;
        require(!(!address(arg0).code.length), "SafeERC20: call to non-contract");
        require(msg.value == arg1, "ETH sent is not equal to amount");
        (bool success, bytes memory ret0) = address(unresolved_420a83e7).transfer(arg1 - ((0x03e8 * arg1) / (unresolved_ac904c63 + 0x03e8)));
        (bool success, bytes memory ret0) = address(unresolved_a036ba60).transfer((0x03e8 * arg1) / (unresolved_ac904c63 + 0x03e8));
        emit Event_dd9dfad7(msg.sender, address(unresolved_420a83e7), address(arg0), arg1 - ((0x03e8 * arg1) / (unresolved_ac904c63 + 0x03e8)));
        emit Event_c8a7b0bd(msg.sender, address(unresolved_a036ba60), address(arg0), (0x03e8 * arg1) / (unresolved_ac904c63 + 0x03e8));
    }
    
    /// @custom:selector    0x0bf25c91
    /// @custom:signature   Unresolved_0bf25c91() public
    function Unresolved_0bf25c91() public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0xe3d80242
    /// @custom:signature   Unresolved_e3d80242(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_e3d80242(address arg0) public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0xd0cddd67
    /// @custom:signature   Unresolved_d0cddd67(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_d0cddd67(address arg0) public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x4ac22b3c
    /// @custom:signature   Unresolved_4ac22b3c() public
    function Unresolved_4ac22b3c() public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0xd1696b16
    /// @custom:signature   Unresolved_d1696b16() public
    function Unresolved_d1696b16() public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x996cba68
    /// @custom:signature   Unresolved_996cba68(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_996cba68(address arg0, address arg1, uint256 arg2) public {
        var_b = unresolved_e2b4ce97;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = unresolved_e2b4ce97;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
}