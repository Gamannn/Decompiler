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
    address public unresolved_c34c08e5;
    uint256 public unresolved_a7c3d71b;
    address public unresolved_8da5cb5b;
    address public unresolved_7770bd15;
    uint256 public unresolved_937e09b1;
    uint256 public unresolved_12ea965d;
    uint256 public unresolved_ab0fe874;
    
    event Event_2cc7fc36();
    event Event_fb961571();
    event Event_9c6393f2();
    event Event_04590a28();
    event Event_408d9e35();
    event Event_2ac7f8ce();
    event Event_d7b8cdf4();
    event Event_23eb3831();
    event Event_cc754a28();
    
    /// @custom:selector    0x89826963
    /// @custom:signature   Unresolved_89826963(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_89826963(uint256 arg0) public {
        require(address(unresolved_c34c08e5) == (address(msg.sender)));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_a7c3d71b = arg0;
        emit Event_cc754a28(arg0);
    }
    
    /// @custom:selector    0x43062ea7
    /// @custom:signature   Unresolved_43062ea7(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_43062ea7(uint256 arg0) public {
        require(address(unresolved_c34c08e5) == (address(msg.sender)));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_ab0fe874 = arg0;
        emit Event_23eb3831(arg0);
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   Unresolved_7362377b() public
    function Unresolved_7362377b() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        require(address(this).balance);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
        emit Event_04590a28(address(this).balance);
    }
    
    /// @custom:selector    0x68d324e7
    /// @custom:signature   Unresolved_68d324e7(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_68d324e7(address arg0) public {
        require(address(unresolved_c34c08e5) == (address(msg.sender)));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_7770bd15 = (address(arg0)) | (uint96(unresolved_7770bd15));
        emit Event_2ac7f8ce(address(arg0 | (uint96(unresolved_7770bd15))));
    }
    
    /// @custom:selector    0xe52c0f24
    /// @custom:signature   Unresolved_e52c0f24(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e52c0f24(uint256 arg0) public {
        require(address(unresolved_c34c08e5) == (address(msg.sender)));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_12ea965d = arg0;
        emit Event_fb961571(arg0);
    }
    
    /// @custom:selector    0x49df728c
    /// @custom:signature   Unresolved_49df728c(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_49df728c(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(var_e.length);
        var_a = 0;
        var_c = address(unresolved_8da5cb5b);
        uint256 var_d = var_e.length;
        if (address(arg0).code.length) {
            (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
            if (var_e.length) {
                emit Event_9c6393f2(var_e.length);
            }
        }
    }
    
    /// @custom:selector    0x92bf2bf1
    /// @custom:signature   Unresolved_92bf2bf1(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_92bf2bf1(uint256 arg0) public {
        require(address(unresolved_c34c08e5) == (address(msg.sender)));
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_937e09b1 = arg0;
        emit Event_d7b8cdf4(arg0);
    }
    
    /// @custom:selector    0x9665b658
    /// @custom:signature   Unresolved_9665b658(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_9665b658(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_c34c08e5 = (address(arg0)) | (uint96(unresolved_c34c08e5));
        emit Event_408d9e35(address(arg0));
    }
    
    /// @custom:selector    0xc59b5562
    /// @custom:signature   Unresolved_c59b5562() public
    function Unresolved_c59b5562() public {
        if (0 == unresolved_12ea965d) {
            if (!block.number < unresolved_12ea965d) {
                if (!unresolved_a7c3d71b) {
                    if (!block.timestamp < unresolved_a7c3d71b) {
                        if (!(address(this).balance) < unresolved_937e09b1) {
                            if (address(this).balance < unresolved_ab0fe874) {
                                (bool success, bytes memory ret0) = address(unresolved_7770bd15).transfer(address(this).balance);
                                emit Event_2cc7fc36(address(this).balance);
                                (bool success, bytes memory ret0) = address(unresolved_7770bd15).transfer(unresolved_ab0fe874);
                                emit Event_2cc7fc36(unresolved_ab0fe874);
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        if (!address(arg0)) {
            unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
        }
    }
}