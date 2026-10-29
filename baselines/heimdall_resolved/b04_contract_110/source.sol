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
    uint256 store_f;
    uint256 public getTarget;
    uint256 public getTargetAmount;
    address public getMiner;
    uint256 public getFinalBlock;
    bytes32 store_d;
    
    event Status(uint256, uint256, uint256);
    event PaidOut(address, uint256);
    
    /// @custom:selector    0x63bd1d4a
    /// @custom:signature   payout() public
    function payout() public {
        require(!block.number < getFinalBlock);
        require(block.number < (getFinalBlock + 0x2af8));
        require(0x02);
        (bool success, bytes memory ret0) = address(store_d / 0x01).transfer((address(this).balance - msg.value) / 0x02);
        require(0x02);
        getTargetAmount = getTargetAmount / 0x02;
        getTarget = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        store_f = block.number - 0x2af8;
        getFinalBlock = block.number + 0x2af8;
        require(0x04);
        require(0x02);
        require(0x08);
        (bool success, bytes memory ret0) = address(getMiner / 0x01).transfer(((address(this).balance - msg.value) / 0x02) + ((address(this).balance - msg.value) / 0x04));
        (bool success, bytes memory ret0) = address(store_d / 0x01).transfer((address(this).balance - msg.value) / 0x08);
        emit PaidOut(address(getMiner / 0x01), ((address(this).balance - msg.value) / 0x02) + ((address(this).balance - msg.value) / 0x04));
        if (0x40) {
            getTargetAmount = (address(this).balance - msg.value) / 0x40;
            getTarget = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
            store_f = block.number - 0x2af8;
            getFinalBlock = block.number + 0x2af8;
            emit Status(getTargetAmount, getTarget, getFinalBlock);
        }
    }
    
    /// @custom:selector    0xbb328a7d
    /// @custom:signature   getPayment() public view returns (address)
    function getPayment() public view returns (address) {
        if (0x04) {
            if (0x02) {
                return ((address(this).balance - msg.value) / 0x02) + ((address(this).balance - msg.value) / 0x04);
            }
        }
    }
}