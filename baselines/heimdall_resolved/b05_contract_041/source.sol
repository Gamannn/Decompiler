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
    uint256 public createTime;
    uint256 public gameCount;
    address public owner;
    uint256 public maxEth;
    uint256 public gameState;
    uint256 public opponentAmount;
    uint256 public ethQuantity;
    uint256 public cut;
    uint256 public minEth;
    address public tokenContract;
    address store_l;
    address public opponent;
    
    event Bet(address, uint256, address, uint256, uint256, uint256, address, uint256);
    
    /// @custom:selector    0x1a1a7993
    /// @custom:signature   random(uint64 arg0) public returns (uint64)
    /// @param              arg0 ["uint64", "bytes8", "int64"]
    function random(uint64 arg0) public returns (uint64) {
        owner = (uint64(keccak256(var_c) / 0x01) * 0x01) | (uint192(owner));
        if (uint64(arg0)) {
            return uint64((owner / 0x01) % (arg0));
        }
    }
    
    /// @custom:selector    0x64f65cc0
    /// @custom:signature   setFinished() public
    function setFinished() public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            gameState = 0x02;
        }
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   withdraw(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdraw(uint256 arg0) public {
        require(address(owner / 0x010000000000000000) == (address(msg.sender)));
        require(address(opponent / 0x01) == 0);
        require(!(address(this).balance - opponentAmount) < arg0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0);
    }
    
    /// @custom:selector    0x727cdf87
    /// @custom:signature   setCut(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setCut(uint256 arg0) public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            if (!arg0 > 0) {
                if (!arg0 > 0x14) {
                    cut = arg0;
                    if (arg0 > 0) {
                        cut = arg0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xb143d6fb
    /// @custom:signature   setRunning() public
    function setRunning() public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            gameState = 0;
        }
    }
    
    /// @custom:selector    0x11610c25
    /// @custom:signature   bet() public payable
    function bet() public payable {
        require(gameState == 0);
        require(msg.value < minEth);
        require(!msg.value < minEth);
        require((ethQuantity + msg.value) < ethQuantity);
        require(!(ethQuantity + msg.value) < ethQuantity);
        ethQuantity = ethQuantity + msg.value;
        require(!(address(opponent / 0x01)) == 0);
        require((opponentAmount + msg.value) < opponentAmount);
        require(!(opponentAmount + msg.value) < opponentAmount);
        require(opponentAmount + msg.value);
        owner = (uint64(keccak256(var_c) / 0x01) * 0x01) | (uint192(owner));
        require(0x64);
        require(uint64((owner / 0x01) % 0x64) > ((opponentAmount * 0x64) / (opponentAmount + msg.value)));
        emit Bet(address(opponent / 0x01), opponentAmount, address(msg.sender), msg.value, (opponentAmount * 0x64) / (opponentAmount + msg.value), uint64((owner / 0x01) % 0x64), address(opponent / 0x01), block.timestamp);
        require(!(address(opponent / 0x01)) == (address(msg.sender)));
        require(0x64);
        require(0x02540be400);
        address var_j = address(msg.sender);
        uint256 var_k = (msg.value * 0x2710) / 0x02540be400;
        require(address(tokenContract / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContract / 0x01).{ gas: gasleft() - 0x02c6, value: 0 ether }mint(var_j, var_k); // call
        require(0x64);
        require(0x02540be400);
        var_j = address(opponent / 0x01);
        var_k = (opponentAmount * 0x2710) / 0x02540be400;
        require(address(tokenContract / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokenContract / 0x01).{ gas: gasleft() - 0x02c6, value: 0 ether }mint(var_j, var_k); // call
        opponent = (address(msg.sender) * 0x01) | (uint96(opponent));
        opponentAmount = msg.value;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   acceptOwnership() public
    function acceptOwnership() public {
        if (address(msg.sender) == (address(store_l / 0x01))) {
            owner = (address(store_l / 0x01) * 0x010000000000000000) | (uint96(owner));
        }
    }
    
    /// @custom:selector    0x26a4e8d2
    /// @custom:signature   setTokenAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setTokenAddress(address arg0) public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            tokenContract = (address(arg0) * 0x01) | (uint96(tokenContract));
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            store_l = (address(arg0) * 0x01) | (uint96(store_l));
        }
    }
    
    /// @custom:selector    0x42226e02
    /// @custom:signature   setMaxEth(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMaxEth(uint256 arg0) public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            if (!arg0 < 0x016345785d8a0000) {
                maxEth = arg0;
            }
        }
    }
    
    /// @custom:selector    0x854d9ed9
    /// @custom:signature   setMinEth(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMinEth(uint256 arg0) public {
        if (address(owner / 0x010000000000000000) == (address(msg.sender))) {
            if (!arg0 < 0x2386f26fc10000) {
                minEth = arg0;
            }
        }
    }
}