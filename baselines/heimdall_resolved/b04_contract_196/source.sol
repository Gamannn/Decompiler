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
    uint256 public constant creator = 499353337312596015200702043449016239763972374656;
    uint256 public constant min_required_amount = 20000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_g;
    uint256 public picops_block;
    bool public contract_enabled;
    uint256 public drain_block;
    address public sale;
    uint256 public contract_eth_value;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public max_raised_amount;
    mapping(bytes32 => bytes32) storage_map_j;
    bool public picops_enabled;
    
    
    /// @custom:selector    0x2d48bcec
    /// @custom:signature   pool_drain(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function pool_drain(address arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(bytes1(contract_enabled / 0x01));
        require(!block.number < drain_block);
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
    
    /// @custom:selector    0xf739ba2f
    /// @custom:signature   picops_withdraw_excess() public
    function picops_withdraw_excess() public {
        require(address(sale / 0x01) == 0);
        require(address(msg.sender) == (address(picops_enabled / 0x01)));
        require(!bytes1(picops_enabled / 0x010000000000000000000000000000000000000000));
        picops_block = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x8a9f8a43
    /// @custom:signature   set_block(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function set_block(uint256 arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(drain_block == 0);
        drain_block = arg0;
    }
    
    /// @custom:selector    0xf3c7e538
    /// @custom:signature   set_successful_verifier(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function set_successful_verifier(address arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        picops_enabled = (address(arg0) * 0x01) | (uint96(picops_enabled));
    }
    
    /// @custom:selector    0x263c493a
    /// @custom:signature   Unresolved_263c493a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_263c493a(uint256 arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(!(address(sale / 0x01)) == 0);
        require(!drain_block == 0);
        require(bytes1(picops_enabled / 0x010000000000000000000000000000000000000000));
        contract_enabled = (arg0 * 0x0100) | (uint248(contract_enabled));
    }
    
    /// @custom:selector    0x81702c34
    /// @custom:signature   refund_me() public
    function refund_me() public {
        require(!bytes1(contract_enabled / 0x01));
        var_a = address(msg.sender);
        storage_map_g[var_a] = 0;
        (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_g[var_a]);
    }
    
    /// @custom:selector    0xc5787fa3
    /// @custom:signature   picops_identity(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function picops_identity(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(picops_enabled / 0x01)));
        require(!bytes1(picops_enabled / 0x010000000000000000000000000000000000000000));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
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
        contract_eth_value = contract_eth_value - storage_map_i[var_e];
        var_e = address(msg.sender);
        var_f = 0;
        storage_map_i[var_e] = 0;
        require(0x64);
        var_c = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_f ether }many_msg_babbage(var_c); // call
        require(var_d.length);
        var_c = 0x5777c72fb022ddf1185d3e2c7bb858862c134080;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_f ether }many_msg_babbage(var_c); // call
        require(var_d.length);
        var_c = address(picops_enabled / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_f ether }many_msg_babbage(var_c); // call
        require(var_d.length);
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_j[var_b];
    }
    
    /// @custom:selector    0xf2bee03d
    /// @custom:signature   set_sale_address(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function set_sale_address(address arg0) public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        require(address(sale / 0x01) == 0);
        require(!bytes1(contract_enabled / 0x01));
        sale = (address(arg0) * 0x01) | (uint96(sale));
    }
    
    /// @custom:selector    0x28b8e9cf
    /// @custom:signature   buy_the_tokens() public
    function buy_the_tokens() public {
        require(address(this).balance > 0x01158e460913d00000);
        require(!bytes1(contract_enabled / 0x01));
        contract_enabled = (0x01 * 0x01) | (uint248(contract_enabled));
        contract_eth_value = address(this).balance;
        (bool success, bytes memory ret0) = address(sale / 0x01).transfer(contract_eth_value);
    }
    
    /// @custom:selector    0x8dc07e46
    /// @custom:signature   picops_is_enabled() public
    function picops_is_enabled() public {
        require(address(msg.sender) == 0x5777c72fb022ddf1185d3e2c7bb858862c134080);
        picops_enabled = ((!bytes1(picops_enabled / 0x010000000000000000000000000000000000000000)) * 0x010000000000000000000000000000000000000000) | (uint248(picops_enabled));
    }
}