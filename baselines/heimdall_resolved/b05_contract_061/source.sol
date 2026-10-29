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
    address public executor;
    uint256 public icoStartTime;
    address public owner;
    address public crowdSale;
    uint256 public minimumContribution;
    uint256 public icoStartBlock;
    uint256 public purchaseCap;
    
    event ICOPurchased(uint256);
    event ICOStartBlockChanged(uint256);
    event TokensWithdrawn(uint256);
    event EtherWithdrawn(uint256);
    event ExecutorChanged(address);
    event CrowdSaleChanged(address);
    event MinimumContributionChanged(uint256);
    event PurchaseCapChanged(uint256);
    event ICOStartTimeChanged(uint256);
    
    /// @custom:selector    0x89826963
    /// @custom:signature   changeICOStartTime(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeICOStartTime(uint256 arg0) public {
        require(address(executor) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        icoStartTime = arg0;
        emit ICOStartTimeChanged(arg0);
    }
    
    /// @custom:selector    0x43062ea7
    /// @custom:signature   changePurchaseCap(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changePurchaseCap(uint256 arg0) public {
        require(address(executor) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        purchaseCap = arg0;
        emit PurchaseCapChanged(arg0);
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   withdrawEther() public
    function withdrawEther() public {
        require(address(owner) == (address(msg.sender)));
        require(address(this).balance);
        (bool success, bytes memory ret0) = address(owner).transfer(address(this).balance);
        emit EtherWithdrawn(address(this).balance);
    }
    
    /// @custom:selector    0x68d324e7
    /// @custom:signature   changeCrowdSale(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeCrowdSale(address arg0) public {
        require(address(executor) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        crowdSale = (address(arg0)) | (uint96(crowdSale));
        emit CrowdSaleChanged(address(arg0 | (uint96(crowdSale))));
    }
    
    /// @custom:selector    0xe52c0f24
    /// @custom:signature   changeICOStartBlock(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeICOStartBlock(uint256 arg0) public {
        require(address(executor) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        icoStartBlock = arg0;
        emit ICOStartBlockChanged(arg0);
    }
    
    /// @custom:selector    0x49df728c
    /// @custom:signature   withdrawTokens(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdrawTokens(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        require(var_d.length);
        var_a = 0;
        var_c = address(owner);
        if (address(arg0).code.length) {
            (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
            if (var_d.length) {
                emit TokensWithdrawn(var_d.length);
            }
        }
    }
    
    /// @custom:selector    0x92bf2bf1
    /// @custom:signature   changeMinimumContribution(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeMinimumContribution(uint256 arg0) public {
        require(address(executor) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        minimumContribution = arg0;
        emit MinimumContributionChanged(arg0);
    }
    
    /// @custom:selector    0x9665b658
    /// @custom:signature   changeExecutor(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeExecutor(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        executor = (address(arg0)) | (uint96(executor));
        emit ExecutorChanged(address(arg0));
    }
    
    /// @custom:selector    0xc59b5562
    /// @custom:signature   buyICO() public
    function buyICO() public {
        if (0 == icoStartBlock) {
            if (!block.number < icoStartBlock) {
                if (!icoStartTime) {
                    if (!block.timestamp < icoStartTime) {
                        if (!(address(this).balance) < minimumContribution) {
                            if (address(this).balance < purchaseCap) {
                                (bool success, bytes memory ret0) = address(crowdSale).transfer(address(this).balance);
                                emit ICOPurchased(address(this).balance);
                                (bool success, bytes memory ret0) = address(crowdSale).transfer(purchaseCap);
                                emit ICOPurchased(purchaseCap);
                            }
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        if (!address(arg0)) {
            owner = (address(arg0)) | (uint96(owner));
        }
    }
}