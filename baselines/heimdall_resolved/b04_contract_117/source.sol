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
    address public wallet;
    uint256 public ethCommission;
    uint256 public endTime;
    
    event ContractEthTransfer(address, uint256);
    
    /// @custom:selector    0xe9bb84c2
    /// @custom:signature   transferEth(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferEth(address arg0, uint256 arg1) public payable {
        require(address(msg.sender) == (address(wallet / 0x01)));
        require(!(address(arg0)) == 0);
        require(!(address(this).balance) < arg1);
        require(!(address(this)) == (address(arg0)));
        require(!bytes1(wallet / 0x010000000000000000000000000000000000000000));
        require(0x01);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit ContractEthTransfer(address(arg0), arg1);
        require(!endTime < block.timestamp);
        require(0);
    }
    
    /// @custom:selector    0xa64b6e5f
    /// @custom:signature   transferTokens(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferTokens(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender) == (address(wallet / 0x01)));
        require(!bytes1(wallet / 0x010000000000000000000000000000000000000000));
        require(0x01);
        uint256 var_a = 0;
        address var_c = address(arg0);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(!endTime < block.timestamp);
        require(0);
    }
    
    /// @custom:selector    0x971e80cb
    /// @custom:signature   setWallet() public payable
    function setWallet() public payable {
        require(!bytes1(wallet / 0x010000000000000000000000000000000000000000));
        require(address(msg.sender) == (address(wallet / 0x01)));
        wallet = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(wallet));
        wallet = 0x3036701878bef791fdce9cb95a99278eed5cf2ec | (uint96(wallet));
    }
}