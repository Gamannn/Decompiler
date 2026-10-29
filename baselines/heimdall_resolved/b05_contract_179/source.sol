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
    uint256 public contract_eth_value;
    address public developer;
    uint256 public earliest_buy_time;
    uint256 public buy_bounty;
    uint256 public eth_cap;
    bool public bought_tokens;
    address public token;
    address public sale;
    bytes32 store_l;
    mapping(bytes32 => bytes32) storage_map_j;
    bool public kill_switch;
    uint256 public withdraw_bounty;
    
    
    /// @custom:selector    0x88a89dd0
    /// @custom:signature   add_to_buy_bounty() public payable
    function add_to_buy_bounty() public payable {
        require(address(developer) == (address(msg.sender)));
        buy_bounty = msg.value + buy_bounty;
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x36bee178
    /// @custom:signature   add_to_withdraw_bounty() public payable
    function add_to_withdraw_bounty() public payable {
        require(address(developer) == (address(msg.sender)));
        withdraw_bounty = msg.value + withdraw_bounty;
    }
    
    /// @custom:selector    0x51cff8d9
    /// @custom:signature   withdraw(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdraw(address arg0) public {
        require(bytes1(bought_tokens));
        require(bytes1(bought_tokens));
        address var_a = address(arg0);
        uint256 var_b = 0;
        require(storage_map_j[var_a]);
        require(bytes1(bought_tokens));
        address var_e = address(this);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_b ether }balanceOf(var_e); // call
        require(var_f.length);
        require(contract_eth_value);
        var_a = address(arg0);
        contract_eth_value = contract_eth_value - storage_map_j[var_a];
        storage_map_j[var_a] = 0;
        var_e = address(developer);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }many_msg_babbage(var_e); // call
        require(var_f.length);
        var_e = address(arg0);
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: storage_map_j[var_a] ether }many_msg_babbage(var_e); // call
        require(var_f.length);
        withdraw_bounty = withdraw_bounty - (withdraw_bounty / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(withdraw_bounty / 0x64);
        var_a = address(arg0);
        storage_map_j[var_a] = 0;
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_j[var_a]);
        withdraw_bounty = withdraw_bounty - (withdraw_bounty / 0x64);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(withdraw_bounty / 0x64);
        require(block.timestamp > (0x0e10 + earliest_buy_time));
    }
    
    /// @custom:selector    0xd4701c35
    /// @custom:signature   Unresolved_d4701c35(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d4701c35(uint256 arg0) public {
        uint256 var_a = var_a + ((0x20 * ((arg0 + 0x1f) / 0x20)) + 0x20);
        require(address(developer) == (address(msg.sender)));
        require(var_a.length < 0x20);
        require((var_a.length + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffe0) < 0x20);
        require(keccak256(var_h) == store_l);
        buy_bounty = 0;
        kill_switch = 0x01 | (uint248(kill_switch));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(buy_bounty);
        require(address(developer) == (address(msg.sender)));
    }
    
    /// @custom:selector    0x02f58015
    /// @custom:signature   claim_bounty() public
    function claim_bounty() public {
        require(!bytes1(bought_tokens));
        require(!block.timestamp < earliest_buy_time);
        require(!bytes1(kill_switch));
        require(address(sale));
        bought_tokens = 0x01 | (uint248(bought_tokens));
        buy_bounty = 0;
        contract_eth_value = (address(this).balance) - (buy_bounty + withdraw_bounty);
        (bool success, bytes memory ret0) = address(sale).transfer(address(this).balance - (buy_bounty + withdraw_bounty));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(buy_bounty);
    }
    
    /// @custom:selector    0x471efe66
    /// @custom:signature   set_addresses(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function set_addresses(address arg0, address arg1) public {
        require(address(developer) == (address(msg.sender)));
        require(!address(sale));
        sale = (uint96(sale)) | (address(arg0));
        token = (uint96(token)) | (address(arg1));
    }
}