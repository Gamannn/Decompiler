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
    uint256 public unresolved_c42bb1e4;
    address public unresolved_ca4b208b;
    uint256 public unresolved_f79dcf8d;
    uint256 public unresolved_15248362;
    uint256 public unresolved_dbfeb17f;
    bool public unresolved_6360fc3f;
    address public unresolved_fc0c546a;
    address public unresolved_6ad1fe02;
    bytes32 store_l;
    mapping(bytes32 => bytes32) storage_map_j;
    bool public unresolved_a089feea;
    uint256 public unresolved_a9726c1e;
    
    
    /// @custom:selector    0x88a89dd0
    /// @custom:signature   Unresolved_88a89dd0() public payable
    function Unresolved_88a89dd0() public payable {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        unresolved_15248362 = msg.value + unresolved_15248362;
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x36bee178
    /// @custom:signature   Unresolved_36bee178() public payable
    function Unresolved_36bee178() public payable {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        unresolved_a9726c1e = msg.value + unresolved_a9726c1e;
    }
    
    /// @custom:selector    0x51cff8d9
    /// @custom:signature   Unresolved_51cff8d9(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_51cff8d9(address arg0) public {
        require(bytes1(unresolved_6360fc3f));
        require(bytes1(unresolved_6360fc3f));
        address var_a = address(arg0);
        uint256 var_b = 0;
        require(storage_map_j[var_a]);
        require(bytes1(unresolved_6360fc3f));
        address var_e = address(this);
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_70a08231(var_e, var_f); // call
        require(var_g.length);
        require(unresolved_c42bb1e4);
        var_a = address(arg0);
        unresolved_c42bb1e4 = unresolved_c42bb1e4 - storage_map_j[var_a];
        storage_map_j[var_a] = 0;
        var_e = address(unresolved_ca4b208b);
        address var_f = ((var_g.length * storage_map_j[var_a]) / unresolved_c42bb1e4) / 0x64;
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }Unresolved_a9059cbb(var_e, var_f); // call
        require(var_g.length);
        var_e = address(arg0);
        var_f = ((var_g.length * storage_map_j[var_a]) / unresolved_c42bb1e4) - (((var_g.length * storage_map_j[var_a]) / unresolved_c42bb1e4) / 0x64);
        require(address(unresolved_fc0c546a).code.length);
        (bool success, bytes memory ret0) = address(unresolved_fc0c546a).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }Unresolved_a9059cbb(var_e, var_f); // call
        require(var_g.length);
        unresolved_a9726c1e = unresolved_a9726c1e - (unresolved_a9726c1e / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(unresolved_a9726c1e / 0x64);
        var_a = address(arg0);
        storage_map_j[var_a] = 0;
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_j[var_a]);
        unresolved_a9726c1e = unresolved_a9726c1e - (unresolved_a9726c1e / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(unresolved_a9726c1e / 0x64);
        require(block.timestamp > (0x0e10 + unresolved_f79dcf8d));
    }
    
    /// @custom:selector    0xd4701c35
    /// @custom:signature   Unresolved_d4701c35(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d4701c35(uint256 arg0) public {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        require(keccak256(var_h) == store_l);
        unresolved_15248362 = 0;
        unresolved_a089feea = 0x01 | (uint248(unresolved_a089feea));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(unresolved_15248362);
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x02f58015
    /// @custom:signature   Unresolved_02f58015() public
    function Unresolved_02f58015() public {
        require(!bytes1(unresolved_6360fc3f));
        require(!block.timestamp < unresolved_f79dcf8d);
        require(!bytes1(unresolved_a089feea));
        require(address(unresolved_6ad1fe02));
        unresolved_6360fc3f = 0x01 | (uint248(unresolved_6360fc3f));
        unresolved_15248362 = 0;
        unresolved_c42bb1e4 = (address(this).balance) - (unresolved_15248362 + unresolved_a9726c1e);
        (bool success, bytes memory ret0) = address(unresolved_6ad1fe02).transfer(address(this).balance - (unresolved_15248362 + unresolved_a9726c1e));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(unresolved_15248362);
    }
    
    /// @custom:selector    0x471efe66
    /// @custom:signature   Unresolved_471efe66(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_471efe66(address arg0, address arg1) public {
        require(address(unresolved_ca4b208b) == (address(msg.sender)));
        require(!address(unresolved_6ad1fe02));
        unresolved_6ad1fe02 = (uint96(unresolved_6ad1fe02)) | (address(arg0));
        unresolved_fc0c546a = (uint96(unresolved_fc0c546a)) | (address(arg1));
    }
}