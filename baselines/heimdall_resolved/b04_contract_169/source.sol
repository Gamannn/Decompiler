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
    uint256 public endsAt;
    mapping(bytes32 => bytes32) storage_map_g;
    string public state;
    uint256 public weiRaised;
    uint256 public tokensSold;
    address public owner;
    bool public finalized;
    uint256 public TokenPerETH;
    address public token;
    uint256 public MAX_GOAL_EBC;
    uint256 public investorCount;
    mapping(bytes32 => bytes32) storage_map_k;
    uint256 public startsAt;
    
    event RateChanged(uint256, uint256);
    event Invested(address, uint256, uint256);
    event EndsAtChanged(uint256);
    
    /// @custom:selector    0x41c0e1b5
    /// @custom:signature   kill() public
    function kill() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        selfdestruct(address(owner / 0x01));
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   buy() public payable
    function buy() public payable {
        require(!bytes1(finalized / 0x01));
        require(startsAt > block.timestamp);
        require(!startsAt > block.timestamp);
        require(!tokensSold > MAX_GOAL_EBC);
        address var_a = address(msg.sender);
        require(!storage_map_g[var_a] == 0);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] + msg.value;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] + (msg.value * TokenPerETH);
        tokensSold = tokensSold + (msg.value * TokenPerETH);
        weiRaised = weiRaised + msg.value;
        uint256 var_d = msg.value;
        emit Invested(address(msg.sender), msg.value, var_d * TokenPerETH);
        address var_f = address(msg.sender);
        uint256 var_g = var_d * TokenPerETH;
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ value: 0 ether }mintToken(var_f, var_g); // call
        require(endsAt > block.timestamp);
    }
    
    /// @custom:selector    0x1aae3460
    /// @custom:signature   investedAmountOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function investedAmountOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0x97b150ca
    /// @custom:signature   tokenAmountOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function tokenAmountOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0x6e50eb3f
    /// @custom:signature   setEndsAt(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setEndsAt(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!bytes1(finalized / 0x01));
        require(!arg0 < block.timestamp);
        endsAt = arg0;
        emit EndsAtChanged(endsAt);
    }
    
    /// @custom:selector    0x4ef39b75
    /// @custom:signature   finalize(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function finalize(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(endsAt < block.timestamp);
        finalized = (0x01 * 0x01) | (uint248(finalized));
        require(address(token / 0x01).code.length);
        (bool success, bytes memory ret0) = address(token / 0x01).{ value: 0 ether }releaseTokenTransfer(); // call
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x34fcf437
    /// @custom:signature   setRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setRate(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!bytes1(finalized / 0x01));
        require(arg0 > 0);
        emit RateChanged(TokenPerETH, arg0);
        TokenPerETH = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
}