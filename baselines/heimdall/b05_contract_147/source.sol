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
    string public unresolved_95d89b41;
    string public unresolved_06fdde03;
    bool public unresolved_b966f350;
    uint256 public unresolved_a6f2ae3a;
    bool public unresolved_313ce567;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public unresolved_18160ddd;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public unresolved_4b750334;
    address public unresolved_8da5cb5b;
    
    event Event_ddf252ad();
    event Event_b733e6a6();
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   Unresolved_a9059cbb(address arg0, uint256 arg1) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_a9059cbb(address arg0, uint256 arg1) public view {
        require(!bytes1(unresolved_b966f350 / 0x01));
        require(arg1 > 0);
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_c[var_a]);
        require(!(storage_map_c[var_a] - arg1) < 0);
        var_a = address(arg0);
        require(!(storage_map_c[var_a] + arg1) < storage_map_c[var_a]);
        require((storage_map_c[var_a] + arg1) > 0);
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   Unresolved_e4849b32(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4849b32(uint256 arg0) public returns (uint256) {
        address var_a = address(msg.sender);
        require(!storage_map_c[var_a] < arg0);
        var_a = address(unresolved_8da5cb5b / 0x01);
        require(!(storage_map_c[var_a] + arg0) < storage_map_c[var_a]);
        var_a = address(unresolved_8da5cb5b / 0x01);
        storage_map_c[var_a] = storage_map_c[var_a] + arg0;
        var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg0;
        require(!arg0 == 0);
        require(arg0);
        require(((arg0 * unresolved_4b750334) / arg0) == unresolved_4b750334);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 * unresolved_4b750334);
        emit Event_ddf252ad(address(msg.sender), address(unresolved_8da5cb5b / 0x01), arg0);
        return arg0 * unresolved_4b750334;
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   Unresolved_05fefda7(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_05fefda7(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_4b750334 = arg0;
        unresolved_a6f2ae3a = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x5f2ef12d
    /// @custom:signature   Unresolved_5f2ef12d(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_5f2ef12d(uint256 arg0) public view {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(bytes1(unresolved_b966f350 / 0x0100));
        require(arg0 > 0);
        require(!(unresolved_18160ddd + arg0) < unresolved_18160ddd);
        require((unresolved_18160ddd + arg0) > 0);
    }
    
    /// @custom:selector    0x19d45a08
    /// @custom:signature   Unresolved_19d45a08() public
    function Unresolved_19d45a08() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(!bytes1(unresolved_b966f350 / 0x010000));
        unresolved_b966f350 = (0 * 0x01) | (uint248(unresolved_b966f350));
        unresolved_b966f350 = (0x01 * 0x0100) | (uint248(unresolved_b966f350));
        unresolved_b966f350 = (0x01 * 0x010000) | (uint248(unresolved_b966f350));
        emit Event_b733e6a6(address(msg.sender), 0x01);
    }
    
    /// @custom:selector    0x8b1cc4f4
    /// @custom:signature   Unresolved_8b1cc4f4(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_8b1cc4f4(uint256 arg0) public view {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 > 0);
        require(!arg0 > unresolved_18160ddd);
        require((unresolved_18160ddd - arg0) > 0);
        address var_a = address(msg.sender);
        require(storage_map_c[var_a] > arg0);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   Unresolved_27e235e3(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_27e235e3(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_i[var_b];
    }
    
    /// @custom:selector    0x853828b6
    /// @custom:signature   Unresolved_853828b6() public
    function Unresolved_853828b6() public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_dd62ed3e(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
        return 0x01;
    }
}