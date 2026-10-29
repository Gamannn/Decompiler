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
    address public owner;
    address public token;
    uint256 public limitTokenForSale;
    uint256 public currentRate;
    
    event GetEther(uint256);
    event ChangeRate(address, uint256);
    event FinishCrowdSale();
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x74e7493b
    /// @custom:signature   changeRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeRate(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        currentRate = arg0;
        emit ChangeRate(address(msg.sender), arg0);
    }
    
    /// @custom:selector    0xf04961ba
    /// @custom:signature   getEther(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getEther(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!arg0 > (address(this).balance));
        (bool success, bytes memory ret0) = address(wallet / 0x01).transfer(arg0);
        emit GetEther(arg0);
    }
    
    /// @custom:selector    0xce0befcf
    /// @custom:signature   remainTokens() public returns (uint256)
    function remainTokens() public returns (uint256) {
        address var_b = address(this);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xd56b2889
    /// @custom:signature   finish() public
    function finish() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_b = address(this);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(owner / 0x01);
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        emit FinishCrowdSale();
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        owner = (address(arg0) * 0x01) | (uint96(owner));
        emit OwnershipTransferred(address(owner / 0x01), address(arg0));
    }
}