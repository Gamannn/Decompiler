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
    bool public unresolved_313ce567;
    string public unresolved_06fdde03;
    uint256 public unresolved_4b750334;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 store_e;
    uint256 store_g;
    uint256 public unresolved_8620410b;
    mapping(bytes32 => bytes32) storage_map_i;
    string public unresolved_95d89b41;
    mapping(bytes32 => bytes32) storage_map_j;
    address public unresolved_8da5cb5b;
    
    event Event_cc16f5db();
    event Event_ddf252ad();
    event Event_48335238();
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        unresolved_18160ddd = unresolved_18160ddd - arg0;
        emit Event_cc16f5db(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x5eb38bef
    /// @custom:signature   Unresolved_5eb38bef(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_5eb38bef(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        store_e = arg0;
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   Unresolved_a6f2ae3a() public payable
    function Unresolved_a6f2ae3a() public payable {
        require(address(msg.sender));
        address var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_8620410b * msg.value));
        var_a = address(msg.sender);
        require(storage_map_b[var_a] + (unresolved_8620410b * msg.value) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_8620410b * msg.value);
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_8620410b * msg.value) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_8620410b * msg.value) - (((unresolved_8620410b * msg.value) * store_e) / 0x64));
        require(!(address(msg.sender).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(msg.sender);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(msg.sender).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(msg.sender).balance))) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(msg.sender).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(msg.sender).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(msg.sender).balance))) - (((unresolved_4b750334 * (store_g - (address(msg.sender).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64);
        require(0x64);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) / unresolved_4b750334);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_b[var_a] + arg1) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = ((arg1 * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + (arg1 - ((arg1 * store_e) / 0x64));
        require(!(address(arg0).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(arg0);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(arg0).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(arg0).balance))) > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(arg0).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(arg0).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(arg0).balance))) - (((unresolved_4b750334 * (store_g - (address(arg0).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64);
        require(0x64);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) / unresolved_4b750334);
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + ((0x20 * ((arg2 + 0x1f) / 0x20)) + 0x20);
        var_d = address(arg0);
        storage_map_i[var_d] = arg1;
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_00000000(var_g); // call
        return 0x01;
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79cc6790(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        unresolved_18160ddd = unresolved_18160ddd - arg1;
        emit Event_cc16f5db(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_23b872dd(address arg0, address arg1, uint256 arg2) public {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_b[var_a] + arg2) > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg1);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = ((arg2 * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + (arg2 - ((arg2 * store_e) / 0x64));
        require(!(address(arg1).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(arg1);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(arg1).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(arg1).balance))) > storage_map_b[var_a]);
        var_a = address(arg1);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(arg1).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(arg1).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(arg1).balance))) - (((unresolved_4b750334 * (store_g - (address(arg1).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64);
        require(0x64);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) / unresolved_4b750334);
    }
    
    /// @custom:selector    0x0c08bf88
    /// @custom:signature   Unresolved_0c08bf88() public
    function Unresolved_0c08bf88() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        selfdestruct(address(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   Unresolved_05fefda7(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_05fefda7(uint256 arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_4b750334 = arg0;
        unresolved_8620410b = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_j[var_b];
    }
    
    /// @custom:selector    0x79c65068
    /// @custom:signature   Unresolved_79c65068(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_79c65068(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        unresolved_18160ddd = arg1 + unresolved_18160ddd;
        emit Event_ddf252ad(0, address(this), arg1);
        emit Event_ddf252ad(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0xe3ffc9a3
    /// @custom:signature   Unresolved_e3ffc9a3() public
    function Unresolved_e3ffc9a3() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   Unresolved_e4849b32(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4849b32(uint256 arg0) public {
        require(unresolved_4b750334);
        require(!(address(this).balance) < (arg0 / unresolved_4b750334));
        require(address(unresolved_8da5cb5b));
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg0);
        var_a = address(unresolved_8da5cb5b);
        require((storage_map_b[var_a] + arg0) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = ((arg0 * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + (arg0 - ((arg0 * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        require(address(unresolved_8da5cb5b));
        var_a = address(unresolved_8da5cb5b);
        require(!storage_map_b[var_a] < (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))));
        var_a = address(unresolved_8da5cb5b);
        require(storage_map_b[var_a] + (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) > storage_map_b[var_a]);
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] - (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance)));
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64) + storage_map_b[var_a];
        var_a = address(unresolved_8da5cb5b);
        storage_map_b[var_a] = storage_map_b[var_a] + ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(!(address(unresolved_8da5cb5b).balance) < store_g);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), ((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64);
        require(0x64);
        emit Event_ddf252ad(address(unresolved_8da5cb5b), address(unresolved_8da5cb5b), (unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) - (((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) * store_e) / 0x64));
        require(unresolved_4b750334);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer((unresolved_4b750334 * (store_g - (address(unresolved_8da5cb5b).balance))) / unresolved_4b750334);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_j[var_b];
    }
    
    /// @custom:selector    0xc91d956c
    /// @custom:signature   Unresolved_c91d956c(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c91d956c(uint256 arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        store_g = 0x038d7ea4c68000 * arg0;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_095ea7b3(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   Unresolved_b414d4b6(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_b414d4b6(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_j[var_b]));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        if (!address(arg0)) {
            unresolved_8da5cb5b = (uint96(unresolved_8da5cb5b)) | (address(arg0));
        }
    }
    
    /// @custom:selector    0xe724529c
    /// @custom:signature   Unresolved_e724529c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e724529c(address arg0, uint256 arg1) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 | (uint248(storage_map_b[var_a]));
        emit Event_48335238(address(arg0), arg1);
    }
}