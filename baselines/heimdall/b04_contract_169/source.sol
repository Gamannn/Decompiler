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
    uint256 public unresolved_0a09284a;
    mapping(bytes32 => bytes32) storage_map_g;
    string public unresolved_c19d93fb;
    uint256 public unresolved_4042b66f;
    uint256 public unresolved_518ab2a8;
    address public unresolved_8da5cb5b;
    bool public unresolved_b3f05b97;
    uint256 public unresolved_3f52c660;
    address public unresolved_fc0c546a;
    uint256 public unresolved_4056fe06;
    uint256 public unresolved_d7e64c00;
    mapping(bytes32 => bytes32) storage_map_k;
    uint256 public unresolved_af468682;
    
    event Event_4ac9052a();
    event Event_9e9d0718();
    event Event_d34bb772();
    
    /// @custom:selector    0x41c0e1b5
    /// @custom:signature   Unresolved_41c0e1b5() public
    function Unresolved_41c0e1b5() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        selfdestruct(address(unresolved_8da5cb5b / 0x01));
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   Unresolved_a6f2ae3a() public payable
    function Unresolved_a6f2ae3a() public payable {
        require(!bytes1(unresolved_b3f05b97 / 0x01));
        require(unresolved_af468682 > block.timestamp);
        require(!unresolved_af468682 > block.timestamp);
        require(!unresolved_518ab2a8 > unresolved_4056fe06);
        address var_a = address(msg.sender);
        require(!storage_map_g[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] + msg.value;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] + (msg.value * unresolved_3f52c660);
        unresolved_518ab2a8 = unresolved_518ab2a8 + (msg.value * unresolved_3f52c660);
        unresolved_4042b66f = unresolved_4042b66f + msg.value;
        uint256 var_d = msg.value;
        emit Event_9e9d0718(address(msg.sender), msg.value, var_d * unresolved_3f52c660);
        address var_f = address(msg.sender);
        uint256 var_g = var_d * unresolved_3f52c660;
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ value: 0 ether }Unresolved_79c65068(var_f, var_g, var_h); // call
        require(unresolved_0a09284a > block.timestamp);
    }
    
    /// @custom:selector    0x1aae3460
    /// @custom:signature   Unresolved_1aae3460(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_1aae3460(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0x97b150ca
    /// @custom:signature   Unresolved_97b150ca(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_97b150ca(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0x6e50eb3f
    /// @custom:signature   Unresolved_6e50eb3f(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_6e50eb3f(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!bytes1(unresolved_b3f05b97 / 0x01));
        require(!arg0 < block.timestamp);
        unresolved_0a09284a = arg0;
        emit Event_d34bb772(unresolved_0a09284a);
    }
    
    /// @custom:selector    0x4ef39b75
    /// @custom:signature   Unresolved_4ef39b75(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_4ef39b75(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(unresolved_0a09284a < block.timestamp);
        unresolved_b3f05b97 = (0x01 * 0x01) | (uint248(unresolved_b3f05b97));
        require(address(unresolved_fc0c546a / 0x01).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a / 0x01).{ value: 0 ether }Unresolved_5f412d4f(var_b); // call
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x34fcf437
    /// @custom:signature   Unresolved_34fcf437(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_34fcf437(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!bytes1(unresolved_b3f05b97 / 0x01));
        require(arg0 > 0);
        emit Event_4ac9052a(unresolved_3f52c660, arg0);
        unresolved_3f52c660 = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
}