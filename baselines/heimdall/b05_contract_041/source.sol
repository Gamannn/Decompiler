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
    uint256 public unresolved_61dcd7ab;
    uint256 public unresolved_4d1975b4;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_54fc85ac;
    uint256 public unresolved_d1f9c24d;
    uint256 public unresolved_beee5852;
    uint256 public unresolved_74eb936b;
    uint256 public unresolved_e6fd604c;
    uint256 public unresolved_f1fb3ace;
    address public unresolved_55a373d6;
    address store_l;
    address public unresolved_93694f67;
    
    event Event_397ab649();
    
    /// @custom:selector    0x1a1a7993
    /// @custom:signature   Unresolved_1a1a7993(uint64 arg0) public returns (uint64)
    /// @param              arg0 ["uint64", "bytes8", "int64"]
    function Unresolved_1a1a7993(uint64 arg0) public returns (uint64) {
        unresolved_8da5cb5b = (uint64(keccak256(var_c) / 0x01) * 0x01) | (uint192(unresolved_8da5cb5b));
        if (uint64(arg0)) {
            return uint64((unresolved_8da5cb5b / 0x01) % (arg0));
        }
    }
    
    /// @custom:selector    0x64f65cc0
    /// @custom:signature   Unresolved_64f65cc0() public
    function Unresolved_64f65cc0() public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            unresolved_d1f9c24d = 0x02;
        }
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   Unresolved_2e1a7d4d(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2e1a7d4d(uint256 arg0) public {
        require(address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender)));
        require(address(unresolved_93694f67 / 0x01) == 0);
        require(!(address(this).balance - unresolved_beee5852) < arg0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0x727cdf87
    /// @custom:signature   Unresolved_727cdf87(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_727cdf87(uint256 arg0) public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            if (!arg0 > 0) {
                if (!arg0 > 0x14) {
                    unresolved_e6fd604c = arg0;
                    if (arg0 > 0) {
                        unresolved_e6fd604c = arg0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xb143d6fb
    /// @custom:signature   Unresolved_b143d6fb() public
    function Unresolved_b143d6fb() public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            unresolved_d1f9c24d = 0;
        }
    }
    
    /// @custom:selector    0x11610c25
    /// @custom:signature   Unresolved_11610c25() public payable
    function Unresolved_11610c25() public payable {
        require(unresolved_d1f9c24d == 0);
        require(msg.value < unresolved_f1fb3ace);
        require(!msg.value < unresolved_f1fb3ace);
        require((unresolved_74eb936b + msg.value) < unresolved_74eb936b);
        require(!(unresolved_74eb936b + msg.value) < unresolved_74eb936b);
        unresolved_74eb936b = unresolved_74eb936b + msg.value;
        require(!(address(unresolved_93694f67 / 0x01)) == 0);
        require((unresolved_beee5852 + msg.value) < unresolved_beee5852);
        require(!(unresolved_beee5852 + msg.value) < unresolved_beee5852);
        require(unresolved_beee5852 + msg.value);
        unresolved_8da5cb5b = (uint64(keccak256(var_c) / 0x01) * 0x01) | (uint192(unresolved_8da5cb5b));
        require(0x64);
        require(uint64((unresolved_8da5cb5b / 0x01) % 0x64) > ((unresolved_beee5852 * 0x64) / (unresolved_beee5852 + msg.value)));
        emit Event_397ab649(address(unresolved_93694f67 / 0x01), unresolved_beee5852, address(msg.sender), msg.value, (unresolved_beee5852 * 0x64) / (unresolved_beee5852 + msg.value), uint64((unresolved_8da5cb5b / 0x01) % 0x64), address(unresolved_93694f67 / 0x01), block.timestamp);
        require(!(address(unresolved_93694f67 / 0x01)) == (address(msg.sender)));
        require(0x64);
        require(0x02540be400);
        address var_j = address(msg.sender);
        uint256 var_k = (msg.value * 0x2710) / 0x02540be400;
        require(address(unresolved_55a373d6 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_55a373d6 / 0x01).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_40c10f19(var_j, var_k, var_l); // call
        require(0x64);
        require(0x02540be400);
        var_j = address(unresolved_93694f67 / 0x01);
        var_k = (unresolved_beee5852 * 0x2710) / 0x02540be400;
        require(address(unresolved_55a373d6 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_55a373d6 / 0x01).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_40c10f19(var_j, var_k, var_l); // call
        unresolved_93694f67 = (address(msg.sender) * 0x01) | (uint96(unresolved_93694f67));
        unresolved_beee5852 = msg.value;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   Unresolved_79ba5097() public
    function Unresolved_79ba5097() public {
        if (address(msg.sender) == (address(store_l / 0x01))) {
            unresolved_8da5cb5b = (address(store_l / 0x01) * 0x010000000000000000) | (uint96(unresolved_8da5cb5b));
        }
    }
    
    /// @custom:selector    0x26a4e8d2
    /// @custom:signature   Unresolved_26a4e8d2(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_26a4e8d2(address arg0) public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            unresolved_55a373d6 = (address(arg0) * 0x01) | (uint96(unresolved_55a373d6));
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            store_l = (address(arg0) * 0x01) | (uint96(store_l));
        }
    }
    
    /// @custom:selector    0x42226e02
    /// @custom:signature   Unresolved_42226e02(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42226e02(uint256 arg0) public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            if (!arg0 < 0x016345785d8a0000) {
                unresolved_54fc85ac = arg0;
            }
        }
    }
    
    /// @custom:selector    0x854d9ed9
    /// @custom:signature   Unresolved_854d9ed9(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_854d9ed9(uint256 arg0) public {
        if (address(unresolved_8da5cb5b / 0x010000000000000000) == (address(msg.sender))) {
            if (!arg0 < 0x2386f26fc10000) {
                unresolved_f1fb3ace = arg0;
            }
        }
    }
}