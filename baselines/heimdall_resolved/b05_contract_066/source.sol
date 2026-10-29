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
    uint256 public soldTokens;
    uint256 public investors;
    uint256 public euroPrice;
    uint256 public hardCap1Stage;
    address public owner;
    uint256 public startPreICO;
    uint256 public buyPrice;
    address public backEndOperator;
    address public token;
    uint256 public weisRaised;
    mapping(bytes32 => bytes32) storage_map_j;
    address public authorize;
    uint256 public endPreICO;
    
    event UpdateDollar(uint256, uint256);
    
    /// @custom:selector    0x31198d19
    /// @custom:signature   transferEthFromContract(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferEthFromContract(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0x63ae8d6c
    /// @custom:signature   setBuyPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setBuyPrice(uint256 arg0) public {
        require(address(msg.sender) == (address(backEndOperator / 0x01)));
        require(address(msg.sender) == (address(owner / 0x01)));
        euroPrice = arg0;
        if (euroPrice) {
            if (0x0a) {
                buyPrice = (0x0de0b6b3a7640000 / euroPrice) / 0x0a;
                emit UpdateDollar(block.timestamp, euroPrice);
            }
        }
    }
    
    /// @custom:selector    0xfb3ab12b
    /// @custom:signature   setEndSale(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setEndSale(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        endPreICO = arg0;
    }
    
    /// @custom:selector    0xb701dc14
    /// @custom:signature   setBackEndAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setBackEndAddress(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        backEndOperator = (address(arg0) * 0x01) | (uint96(backEndOperator));
    }
    
    /// @custom:selector    0x9b19251a
    /// @custom:signature   whitelist(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function whitelist(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_j[var_b] / 0x01));
    }
    
    /// @custom:selector    0xba8029bb
    /// @custom:signature   setStartSale(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setStartSale(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        startPreICO = arg0;
    }
    
    /// @custom:selector    0x274448ff
    /// @custom:signature   investedEther(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function investedEther(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_j[var_b];
    }
}