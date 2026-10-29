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
    uint256 public oneEth;
    uint256 public decimals;
    string public name;
    uint256 public icoEndDate;
    address public owner;
    uint256 public totalSupply;
    address public ethFundMain;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public tokens;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == (address(owner / 0x01)));
        tokens = arg1 * (0x0a ** decimals);
        var_a = address(arg0);
        storage_map_f[var_a] = storage_map_f[var_a] + tokens;
        var_a = address(owner / 0x01);
        storage_map_f[var_a] = storage_map_f[var_a] - tokens;
        emit Transfer(address(owner / 0x01), address(arg0), tokens);
        return 0;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        tokens = arg2 * (0x0a ** decimals);
        address var_a = address(arg0);
        require(storage_map_f[var_a] < tokens);
        require(storage_map_f[var_a] < tokens);
        require(!storage_map_f[var_a] < tokens);
        var_a = address(arg0);
        storage_map_f[var_a] = storage_map_f[var_a] - tokens;
        var_a = address(msg.sender);
        storage_map_f[var_a] = storage_map_f[var_a] - tokens;
        var_a = address(arg1);
        storage_map_f[var_a] = storage_map_f[var_a] + tokens;
        emit Transfer(address(arg0), address(arg1), tokens);
        return 0x01;
    }
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   drain() public
    function drain() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(ethFundMain / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0xcd7a2c3b
    /// @custom:signature   ResumeICO() public
    function ResumeICO() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        require(address(arg0) == 0);
        require(!(address(arg1)) == 0);
        var_a = address(arg1);
        return storage_map_f[var_a];
    }
    
    /// @custom:selector    0xcf5ae516
    /// @custom:signature   PauseICO() public
    function PauseICO() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        tokens = arg1 * (0x0a ** decimals);
        var_a = address(arg0);
        storage_map_f[var_a] = tokens;
        emit Approval(address(msg.sender), address(arg0), tokens);
        return 0x01;
    }
}