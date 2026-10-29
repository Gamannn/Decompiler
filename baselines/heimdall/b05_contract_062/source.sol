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
    uint256 public constant unresolved_54fd4d50 = 1;
    
    uint256 public unresolved_c5c4744c;
    bytes32 store_k;
    bytes32 store_a;
    address public unresolved_6e66f6e9;
    address public unresolved_02d05d3f;
    bool public unresolved_c19d93fb;
    uint256 public unresolved_38771242;
    uint256 public unresolved_07c24086;
    uint256 public unresolved_ce845d1d;
    uint256 public unresolved_936c9bc9;
    string public unresolved_fa4f5511;
    uint256 public unresolved_78e97925;
    
    event Event_aeb3ebd0();
    event Event_ee94ee98();
    event Event_101a889b();
    event Event_304e48bb();
    
    /// @custom:selector    0xbc31c1c1
    /// @custom:signature   Unresolved_bc31c1c1(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_bc31c1c1(uint256 arg0) public view returns (uint256) {
        if (arg0 < 0x04) {
            return store_a;
        }
    }
    
    /// @custom:selector    0xbef4876b
    /// @custom:signature   Unresolved_bef4876b() public
    function Unresolved_bef4876b() public {
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(bytes1(unresolved_c19d93fb) == 0x02);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        unresolved_ce845d1d = 0;
        var_c = address(unresolved_02d05d3f);
        uint256 var_d = var_e.length;
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: unresolved_ce845d1d ether }Unresolved_a9059cbb(var_c, var_d); // call
        (bool success, bytes memory ret0) = address(unresolved_02d05d3f).transfer(address(this).balance);
        emit Event_101a889b(address(unresolved_02d05d3f));
        emit Event_aeb3ebd0(address(unresolved_02d05d3f), var_e.length);
    }
    
    /// @custom:selector    0x86f32586
    /// @custom:signature   Unresolved_86f32586() public
    function Unresolved_86f32586() public {
        require(!block.timestamp > unresolved_07c24086);
        require(!block.timestamp > unresolved_07c24086);
        require(!block.timestamp > unresolved_936c9bc9);
        require(!block.timestamp > unresolved_936c9bc9);
        unresolved_c19d93fb = 0x02 | (uint248(unresolved_c19d93fb));
        unresolved_38771242 = block.timestamp;
        emit Event_ee94ee98(unresolved_c5c4744c);
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(bytes1(unresolved_c19d93fb) == 0x02);
        uint256 var_b = 0;
        address var_c = address(this);
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_70a08231(var_c, var_d); // call
        unresolved_ce845d1d = 0;
        var_b = 0;
        var_c = address(unresolved_02d05d3f);
        uint256 var_d = var_e.length;
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: var_b ether }Unresolved_a9059cbb(var_c, var_d); // call
        (bool success, bytes memory ret0) = address(unresolved_02d05d3f).transfer(address(this).balance);
        emit Event_101a889b(address(unresolved_02d05d3f));
        emit Event_aeb3ebd0(address(unresolved_02d05d3f), var_e.length);
        if (!(unresolved_c19d93fb) > 0x02) {
            if (!(unresolved_c19d93fb) == 0x01) {
                unresolved_c19d93fb = 0x01 | (uint248(unresolved_c19d93fb));
                if (!block.timestamp < unresolved_936c9bc9) {
                    unresolved_c19d93fb = 0x01 | (uint248(unresolved_c19d93fb));
                }
            }
        }
    }
    
    /// @custom:selector    0xd7bb99ba
    /// @custom:signature   Unresolved_d7bb99ba() public
    function Unresolved_d7bb99ba() public {
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(!(bytes1(unresolved_c19d93fb)) == 0x02);
        require(!(msg.value + unresolved_c5c4744c) < unresolved_c5c4744c);
        unresolved_c5c4744c = msg.value + unresolved_c5c4744c;
        unresolved_ce845d1d = msg.value + unresolved_c5c4744c;
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(!(bytes1(unresolved_c19d93fb)) == 0);
        require(!(bytes1(unresolved_c19d93fb)) == 0);
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(!(bytes1(unresolved_c19d93fb)) == 0);
        require(!(bytes1(unresolved_c19d93fb)) == 0);
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(!(bytes1(unresolved_c19d93fb)) == 0);
        require(!(bytes1(unresolved_c19d93fb)) == 0);
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(!(bytes1(unresolved_c19d93fb)) == 0x01);
        require(msg.value);
        require(((store_k * msg.value) / msg.value) == store_k);
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        uint256 var_d = store_k * msg.value;
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        emit Event_304e48bb(address(msg.sender), msg.value, unresolved_c5c4744c);
        emit Event_aeb3ebd0(address(msg.sender), store_k * msg.value);
        require(!block.timestamp > unresolved_07c24086);
        require(!block.timestamp > unresolved_07c24086);
        require(!block.timestamp > unresolved_936c9bc9);
        require(!block.timestamp > unresolved_936c9bc9);
        unresolved_c19d93fb = 0x02 | (uint248(unresolved_c19d93fb));
        unresolved_38771242 = block.timestamp;
        emit Event_ee94ee98(unresolved_c5c4744c);
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(bytes1(unresolved_c19d93fb) == 0x02);
        var_a = 0;
        var_c = address(this);
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        unresolved_ce845d1d = 0;
        var_a = 0;
        var_c = address(unresolved_02d05d3f);
        var_d = var_f.length;
        require(address(unresolved_6e66f6e9).code.length);
        (bool success, bytes memory ret0) = address(unresolved_6e66f6e9).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d, var_g); // call
        (bool success, bytes memory ret0) = address(unresolved_02d05d3f).transfer(address(this).balance);
        emit Event_101a889b(address(unresolved_02d05d3f));
        emit Event_aeb3ebd0(address(unresolved_02d05d3f), var_f.length);
        require(!(bytes1(unresolved_c19d93fb)) > 0x02);
        require(!(bytes1(unresolved_c19d93fb)) == 0x01);
        unresolved_c19d93fb = 0x01 | (uint248(unresolved_c19d93fb));
        require(!block.timestamp < unresolved_936c9bc9);
        unresolved_c19d93fb = 0x01 | (uint248(unresolved_c19d93fb));
        if (msg.value) {
            if (!block.timestamp < (0x1baf80 + unresolved_78e97925)) {
            }
            if (msg.value) {
                if (!block.timestamp < (0x127500 + unresolved_78e97925)) {
                }
                if (msg.value) {
                    if (!block.timestamp < (0x093a80 + unresolved_78e97925)) {
                    }
                }
            }
        }
    }
}