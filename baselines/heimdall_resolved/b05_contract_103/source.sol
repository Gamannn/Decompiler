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
    address public creator;
    uint256 public priceInWei;
    address public tokenExchanged;
    uint256 public multiplier;
    
    event EthFundTransfer(uint256);
    event TokenFundTransfer(uint256);
    
    /// @custom:selector    0xb597e784
    /// @custom:signature   setTokenPriceInWei(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTokenPriceInWei(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(creator / 0x01)));
        require(!bytes1(tokenExchanged / 0x010000000000000000000000000000000000000000));
        priceInWei = arg0;
        return 0x01;
    }
    
    /// @custom:selector    0x75e01780
    /// @custom:signature   startExchange() public returns (bool)
    function startExchange() public returns (bool) {
        require(address(msg.sender) == (address(creator / 0x01)));
        tokenExchanged = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(tokenExchanged));
        return 0x01;
    }
    
    /// @custom:selector    0xd05c78da
    /// @custom:signature   safeMul(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function safeMul(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(!arg0 == 0);
        require(arg0);
        require(((arg0 * arg1) / arg0) == arg1);
        return arg0 * arg1;
        return 0;
    }
    
    /// @custom:selector    0xfe389e09
    /// @custom:signature   removeContract() public
    function removeContract() public {
        require(address(msg.sender) == (address(creator / 0x01)));
        require(!bytes1(tokenExchanged / 0x010000000000000000000000000000000000000000));
        selfdestruct(address(msg.sender));
    }
    
    /// @custom:selector    0x1927a754
    /// @custom:signature   drainEther() public returns (bool)
    function drainEther() public returns (bool) {
        require(address(msg.sender) == (address(creator / 0x01)));
        require(!bytes1(tokenExchanged / 0x010000000000000000000000000000000000000000));
        (bool success, bytes memory ret0) = address(creator / 0x01).transfer(address(this).balance);
        return 0;
        emit EthFundTransfer(address(this).balance);
        return 0x01;
    }
    
    /// @custom:selector    0xb5931f7c
    /// @custom:signature   safeDiv(uint256 arg0, uint256 arg1) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function safeDiv(uint256 arg0, uint256 arg1) public pure returns (uint256) {
        require(arg1 > 0);
        require(arg1);
        require(arg1);
        require(arg0 == ((arg1 * (arg0 / arg1)) + (arg0 % arg1)));
        return arg0 / arg1;
    }
    
    /// @custom:selector    0xdb40e896
    /// @custom:signature   stopExchange() public returns (bool)
    function stopExchange() public returns (bool) {
        require(address(msg.sender) == (address(creator / 0x01)));
        tokenExchanged = (0 * 0x010000000000000000000000000000000000000000) | (uint248(tokenExchanged));
        return 0x01;
    }
    
    /// @custom:selector    0xef1706ce
    /// @custom:signature   drainTokens() public returns (bool)
    function drainTokens() public returns (bool) {
        require(address(msg.sender) == (address(creator / 0x01)));
        require(!bytes1(tokenExchanged / 0x010000000000000000000000000000000000000000));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(tokenExchanged / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenExchanged / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        var_a = 0;
        var_c = address(creator / 0x01);
        require(address(tokenExchanged / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenExchanged / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        if (!var_e.length) {
            return 0;
            emit TokenFundTransfer(address(this).balance);
            return 0x01;
        }
    }
}