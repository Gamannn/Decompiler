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
    uint256 public constant creator = 263644063236429611827333331426871782442783663468;
    uint256 public constant min_required_amount = 20000000000000000000;
    
    bool public contract_enabled;
    mapping(bytes32 => bytes32) storage_map_a;
    mapping(bytes32 => bytes32) storage_map_e;
    uint256 public contract_eth_value;
    uint256 public claim_block;
    address public sale;
    uint256 public h_pwd;
    uint256 public s_pwd;
    uint256 public change_block;
    uint256 public creator_fee;
    mapping(bytes32 => bytes32) storage_map_k;
    bool public is_verified;
    
    
    /// @custom:selector    0x9583102a
    /// @custom:signature   verify_send(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function verify_send(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_a[var_a] < arg1);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0x2d48bcec
    /// @custom:signature   pool_drain(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function pool_drain(address arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        require(!block.number < claim_block);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        var_a = 0;
        var_c = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(var_e.length);
    }
    
    /// @custom:selector    0x1f960571
    /// @custom:signature   picops_balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function picops_balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x9eddfb1b
    /// @custom:signature   delay_pool_change_block(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function delay_pool_change_block(uint256 arg0) public {
        require(arg0 > change_block);
        change_block = arg0;
    }
    
    /// @custom:selector    0xf3c7e538
    /// @custom:signature   set_successful_verifier(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function set_successful_verifier(address arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        is_verified = (address(arg0) * 0x01) | (uint96(is_verified));
    }
    
    /// @custom:selector    0x2dbd606e
    /// @custom:signature   set_sale_address(address arg0, bytes32 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function set_sale_address(address arg0, bytes32 arg1) public {
        require(uint256(keccak256(var_b)) == (uint256(s_pwd)));
        require(uint256(keccak256(var_b)) == (uint256(s_pwd)));
        require(block.number > change_block);
        sale = (address(arg0) * 0x01) | (uint96(sale));
    }
    
    /// @custom:selector    0x81702c34
    /// @custom:signature   refund_me() public
    function refund_me() public {
        require(address(this).balance > 0);
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x263c493a
    /// @custom:signature   Unresolved_263c493a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_263c493a(uint256 arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        contract_enabled = (arg0 * 0x0100) | (uint248(contract_enabled));
    }
    
    /// @custom:selector    0xfcfdbc23
    /// @custom:signature   perform_withdraw(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function perform_withdraw(address arg0) public {
        require(bytes1(contract_enabled / 0x01));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(!var_d.length == 0);
        require(contract_eth_value);
        var_e = address(msg.sender);
        contract_eth_value = contract_eth_value - storage_map_k[var_e];
        var_e = address(msg.sender);
        var_f = 0;
        storage_map_k[var_e] = 0;
        require(0x64);
        var_c = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_f ether }many_msg_babbage(var_c); // call
        require(var_d.length);
        var_c = address(is_verified / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_f ether }many_msg_babbage(var_c); // call
        require(var_d.length);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x59e05c5f
    /// @custom:signature   delay_pool_drain_block(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function delay_pool_drain_block(uint256 arg0) public {
        require(arg0 > claim_block);
        claim_block = arg0;
    }
    
    /// @custom:selector    0x6127cfd9
    /// @custom:signature   verify_withdraw() public
    function verify_withdraw() public {
        var_a = address(msg.sender);
        storage_map_a[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xebdfe5ad
    /// @custom:signature   Unresolved_ebdfe5ad(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ebdfe5ad(uint256 arg0) public {
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        is_verified = (arg0 * 0x010000000000000000000000000000000000000000) | (uint248(is_verified));
    }
    
    /// @custom:selector    0x0732717d
    /// @custom:signature   buy_the_tokens(bytes32 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function buy_the_tokens(bytes32 arg0) public {
        require(address(this).balance > 0x01158e460913d00000);
        require(!bytes1(contract_enabled / 0x01));
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        require(address(msg.sender) == 0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c);
        contract_enabled = (0x01 * 0x01) | (uint248(contract_enabled));
        require(0x64);
        creator_fee = (address(this).balance) / 0x64;
        contract_eth_value = (address(this).balance) - creator_fee;
        (bool success, bytes memory ret0) = address(0x2e2e356b67d82d6f4f5d54ffcbcfff4351d2e56c).transfer(creator_fee);
        (bool success, bytes memory ret0) = address(sale / 0x01).transfer(contract_eth_value);
    }
    
    /// @custom:selector    0xcb7c05e7
    /// @custom:signature   verify_fund() public payable
    function verify_fund() public payable {
        if (is_verified / 0x010000000000000000000000000000000000000000) {
            address var_a = address(msg.sender);
            storage_map_a[var_a] = storage_map_a[var_a] + msg.value;
        }
    }
}