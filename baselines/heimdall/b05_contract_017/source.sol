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
    uint256 public constant unresolved_a27ee939 = 498383821875289942524483039351262496828776920833;
    uint256 public constant unresolved_9b60a443 = 445042738978614185711745616914823443312577058417;
    uint256 public constant unresolved_d6a595ac = 1219215734855115398575518112240499899414816544142;
    uint256 public constant unresolved_d7ba95ca = 100;
    uint256 public constant unresolved_d6a527eb = 800;
    uint256 public constant unresolved_0b073865 = 5;
    uint256 public constant unresolved_fc0c546a = 793866678931770544722948401055383085860008407606;
    
    address public unresolved_8da5cb5b;
    uint256 public unresolved_4b750334;
    uint256 public unresolved_afbd3b7f;
    
    event Event_d7052e17();
    event Event_8be0079c();
    
    /// @custom:selector    0xa4b910fb
    /// @custom:signature   Unresolved_a4b910fb(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_a4b910fb(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        uint256 var_a = 0;
        address var_c = address(unresolved_8da5cb5b / 0x01);
        uint256 var_d = arg0;
        require(address(0x8b0e368af9d27252121205b1db24d9e48f62b236).code.length);
        (bool success, bytes memory ret0) = address(0x8b0e368af9d27252121205b1db24d9e48f62b236).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        return var_e.length;
    }
    
    /// @custom:selector    0x4f5539c0
    /// @custom:signature   Unresolved_4f5539c0(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_4f5539c0(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        unresolved_4b750334 = arg0 * 0xe8d4a51000;
    }
    
    /// @custom:selector    0xe4942930
    /// @custom:signature   Unresolved_e4942930(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e4942930(uint256 arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        require(arg0 < 0x05);
        unresolved_afbd3b7f = arg0;
    }
    
    /// @custom:selector    0x41852eb2
    /// @custom:signature   Unresolved_41852eb2() public payable
    function Unresolved_41852eb2() public payable {
        require(unresolved_4b750334);
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(0x8b0e368af9d27252121205b1db24d9e48f62b236).code.length);
        (bool success, bytes memory ret0) = address(0x8b0e368af9d27252121205b1db24d9e48f62b236).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_70a08231(var_c, var_d); // call
        require(!msg.value > (var_e.length * unresolved_4b750334));
        require(!(msg.value - (var_e.length * unresolved_4b750334)) > 0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(msg.value - (var_e.length * unresolved_4b750334));
        require(!(msg.value / unresolved_4b750334) > unresolved_afbd3b7f);
        var_a = 0;
        var_c = address(msg.sender);
        uint256 var_d = msg.value / unresolved_4b750334;
        require(address(0x8b0e368af9d27252121205b1db24d9e48f62b236).code.length);
        (bool success, bytes memory ret0) = address(0x8b0e368af9d27252121205b1db24d9e48f62b236).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_a9059cbb(var_c, var_d); // call
        require(var_e.length);
        require(0x03e8);
        (bool success, bytes memory ret0) = address(0x4df46817dc0e8dd69d7da51b0e2347f5efdb9671).transfer((msg.value * 0x0320) / 0x03e8);
        require(0x03e8);
        (bool success, bytes memory ret0) = address(0xd58f863de3bb877f24996291cc3c659b3550d58e).transfer((msg.value * 0x64) / 0x03e8);
        require(0x03e8);
        (bool success, bytes memory ret0) = address(0x574c4db1e399859753a09d65b6c5586429663701).transfer((msg.value * 0x05) / 0x03e8);
        uint256 var_b = msg.value;
        emit Event_d7052e17(address(msg.sender), msg.value, var_b / unresolved_4b750334);
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        emit Event_8be0079c(address(unresolved_8da5cb5b / 0x01), address(arg0));
        unresolved_8da5cb5b = (address(arg0) * 0x01) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x384db9fc
    /// @custom:signature   Unresolved_384db9fc(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_384db9fc(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(unresolved_8da5cb5b / 0x01)));
        if (address(this).balance < arg0) {
            return 0;
            (bool success, bytes memory ret0) = address(unresolved_8da5cb5b / 0x01).transfer(arg0);
            return success;
        }
    }
}