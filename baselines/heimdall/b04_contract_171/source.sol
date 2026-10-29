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
    uint256 public unresolved_6a98e8d5;
    address public unresolved_2c2ccdfb;
    uint256 public unresolved_f309051c;
    uint256 public unresolved_40fea7a6;
    mapping(bytes32 => bytes32) storage_map_c;
    address public unresolved_61f7ba58;
    uint256 public unresolved_ae82e5e4;
    
    event Event_8be0079c();
    
    /// @custom:selector    0x0292de45
    /// @custom:signature   Unresolved_0292de45(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_0292de45(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        address var_b = address(arg0);
        require(address(unresolved_2c2ccdfb / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_2c2ccdfb / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
    }
    
    /// @custom:selector    0x40cbe83d
    /// @custom:signature   Unresolved_40cbe83d(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_40cbe83d(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x7b2868d2
    /// @custom:signature   Unresolved_7b2868d2() public
    function Unresolved_7b2868d2() public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        require(!unresolved_ae82e5e4 == 0);
        require(unresolved_ae82e5e4);
        require(((unresolved_ae82e5e4 * unresolved_6a98e8d5) / unresolved_ae82e5e4) == unresolved_6a98e8d5);
        require(!address(this).balance > (unresolved_ae82e5e4 * unresolved_6a98e8d5));
        require(!(unresolved_ae82e5e4 * unresolved_6a98e8d5) > address(this).balance);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance - (unresolved_ae82e5e4 * unresolved_6a98e8d5));
    }
    
    /// @custom:selector    0xfecb072d
    /// @custom:signature   Unresolved_fecb072d(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_fecb072d(uint256 arg0) public view returns (bool) {
        uint256 var_b = arg0;
        return !(!bytes1(storage_map_c[var_b] / 0x01));
    }
    
    /// @custom:selector    0x93f10108
    /// @custom:signature   Unresolved_93f10108(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_93f10108(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        unresolved_40fea7a6 = arg0;
    }
    
    /// @custom:selector    0xd5563f31
    /// @custom:signature   Unresolved_d5563f31(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d5563f31(uint256 arg0) public {
        uint256 var_a = arg0;
        require((bytes1(storage_map_h[var_a] / 0x01)) == 0x01);
        var_a = arg0;
        uint256 var_d = arg0;
        require(address(unresolved_2c2ccdfb / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_2c2ccdfb / 0x01).{ value: 0 ether }Unresolved_4ad8c938(var_d); // call
        require(address(this).balance < unresolved_ae82e5e4);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(unresolved_ae82e5e4);
    }
    
    /// @custom:selector    0xed393338
    /// @custom:signature   Unresolved_ed393338(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_ed393338(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        uint256 var_a = arg0;
        require(!(bytes1(storage_map_h[var_a] / 0x01)) == arg1);
        var_a = arg0;
        storage_map_h[var_a] = (arg1 * 0x01) | (uint248(storage_map_h[var_a]));
        require(!arg1);
        require(!(unresolved_6a98e8d5 + 0x01) < unresolved_6a98e8d5);
        unresolved_6a98e8d5 = unresolved_6a98e8d5 + 0x01;
        require(!0x01 > unresolved_6a98e8d5);
        unresolved_6a98e8d5 = unresolved_6a98e8d5 - 0x01;
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   Unresolved_715018a6() public
    function Unresolved_715018a6() public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        uint256 var_b = 0;
        emit Event_8be0079c(address(unresolved_8f32d59b / 0x01), 0);
        unresolved_8f32d59b = var_b | (uint96(unresolved_8f32d59b));
    }
    
    /// @custom:selector    0x4994f196
    /// @custom:signature   Unresolved_4994f196(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4994f196(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        unresolved_f309051c = arg0;
    }
    
    /// @custom:selector    0xf3086939
    /// @custom:signature   Unresolved_f3086939(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f3086939(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        uint256 var_b = arg0;
        require(address(unresolved_61f7ba58 / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_61f7ba58 / 0x01).{ value: 0 ether }Unresolved_96b5a755(var_b); // call
    }
    
    /// @custom:selector    0xdb2e21bc
    /// @custom:signature   Unresolved_db2e21bc() public
    function Unresolved_db2e21bc() public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x7f0b27e5
    /// @custom:signature   Unresolved_7f0b27e5(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_7f0b27e5(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        unresolved_ae82e5e4 = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        require(!(address(arg0)) == 0);
        emit Event_8be0079c(address(unresolved_8f32d59b / 0x01), address(arg0));
        unresolved_8f32d59b = (address(arg0) * 0x01) | (uint96(unresolved_8f32d59b));
    }
    
    /// @custom:selector    0xbba52e38
    /// @custom:signature   Unresolved_bba52e38(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_bba52e38(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8f32d59b / 0x01)));
        uint256 var_a = arg0;
        storage_map_h[var_a] = arg1;
    }
}