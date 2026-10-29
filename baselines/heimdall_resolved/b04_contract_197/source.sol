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
    uint256 public contract_eth_value;
    uint256 public eth_minimum;
    address public developer;
    bool public token_set;
    address public token;
    uint256 public refund_eth_value;
    address public sale;
    bool public kill_switch;
    uint256 public refund_contract_eth_value;
    mapping(bytes32 => bytes32) storage_map_f;
    mapping(bytes32 => bytes32) storage_map_j;
    bytes32 store_d;
    
    
    /// @custom:selector    0x2a707d2c
    /// @custom:signature   Unresolved_2a707d2c(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_2a707d2c(uint256 arg0, uint256 arg1) public {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(address(developer) == (address(msg.sender)));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        require(keccak256(var_h) == store_d);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg1);
        require(address(developer) == (address(msg.sender)));
    }
    
    /// @custom:selector    0xcc63a3c9
    /// @custom:signature   set_token(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function set_token(address arg0) public {
        require(address(developer) == (address(msg.sender)));
        token = (uint96(token)) | (address(arg0));
        token_set = 0x0100 | (uint248(token_set));
    }
    
    /// @custom:selector    0x3166f49f
    /// @custom:signature   balances_for_refund(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances_for_refund(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xd4701c35
    /// @custom:signature   Unresolved_d4701c35(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d4701c35(uint256 arg0) public {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(address(developer) == (address(msg.sender)));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        require(keccak256(var_h) == store_d);
        kill_switch = 0x01 | (uint248(kill_switch));
        require(address(developer) == (address(msg.sender)));
        kill_switch = 0x01 | (uint248(kill_switch));
    }
    
    /// @custom:selector    0x9cd3cb5d
    /// @custom:signature   withdraw_token(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdraw_token(address arg0) public {
        address var_a = address(msg.sender);
        uint256 var_b = 0;
        require(storage_map_j[var_a]);
        require(!(address(sale)) == (address(msg.sender)));
        require(bytes1(token_set));
        address var_e = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_b ether }balanceOf(var_e); // call
        require(var_f.length);
        require(contract_eth_value);
        var_a = address(msg.sender);
        contract_eth_value = contract_eth_value - storage_map_j[var_a];
        storage_map_j[var_a] = 0;
        var_e = address(developer);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }many_msg_babbage(var_e); // call
        require(var_f.length);
        var_e = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }many_msg_babbage(var_e); // call
        require(var_f.length);
        var_a = address(msg.sender);
        storage_map_j[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_j[var_a]);
    }
    
    /// @custom:selector    0x50d7d290
    /// @custom:signature   withdraw_refund() public
    function withdraw_refund() public {
        require(refund_eth_value);
        address var_a = address(msg.sender);
        require(storage_map_j[var_a]);
        require(refund_contract_eth_value);
        var_a = address(msg.sender);
        refund_contract_eth_value = refund_contract_eth_value - storage_map_j[var_a];
        refund_eth_value = refund_eth_value - ((storage_map_j[var_a] * refund_eth_value) / refund_contract_eth_value);
        storage_map_j[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer((storage_map_j[var_a] * refund_eth_value) / refund_contract_eth_value);
    }
}