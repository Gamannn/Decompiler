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
    uint256 public unresolved_f00e6a2a;
    uint256 public unresolved_91ac4b88;
    address public unresolved_302c11ca;
    uint256 public unresolved_d31cca93;
    bytes32 store_d;
    
    event Event_d42cacab();
    event Event_85614384();
    
    /// @custom:selector    0x63bd1d4a
    /// @custom:signature   Unresolved_63bd1d4a() public
    function Unresolved_63bd1d4a() public {
        require(!block.number < unresolved_d31cca93);
        require(block.number < (unresolved_d31cca93 + 0x2af8));
        require(0x02);
        (bool success, bytes memory ret0) = address(store_d / 0x01).transfer((address(this).balance - msg.value) / 0x02);
        require(0x02);
        unresolved_91ac4b88 = unresolved_91ac4b88 / 0x02;
        unresolved_f00e6a2a = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
        store_f = block.number - 0x2af8;
        unresolved_d31cca93 = block.number + 0x2af8;
        require(0x04);
        require(0x02);
        require(0x08);
        (bool success, bytes memory ret0) = address(unresolved_302c11ca / 0x01).transfer(((address(this).balance - msg.value) / 0x02) + ((address(this).balance - msg.value) / 0x04));
        (bool success, bytes memory ret0) = address(store_d / 0x01).transfer((address(this).balance - msg.value) / 0x08);
        emit Event_85614384(address(unresolved_302c11ca / 0x01), ((address(this).balance - msg.value) / 0x02) + ((address(this).balance - msg.value) / 0x04));
        if (0x40) {
            unresolved_91ac4b88 = (address(this).balance - msg.value) / 0x40;
            unresolved_f00e6a2a = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff;
            store_f = block.number - 0x2af8;
            unresolved_d31cca93 = block.number + 0x2af8;
            emit Event_d42cacab(unresolved_91ac4b88, unresolved_f00e6a2a, unresolved_d31cca93);
        }
    }
    
    /// @custom:selector    0xbb328a7d
    /// @custom:signature   Unresolved_bb328a7d() public view returns (address)
    function Unresolved_bb328a7d() public view returns (address) {
        if (0x04) {
            if (0x02) {
                return ((address(this).balance - msg.value) / 0x02) + ((address(this).balance - msg.value) / 0x04);
            }
        }
    }
}