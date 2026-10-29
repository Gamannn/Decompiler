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
    uint256 public unresolved_5c062d6c;
    bytes32 store_c;
    bytes32 store_b;
    bytes32 store_e;
    uint256 store_g;
    uint256 public unresolved_c9e3af7e;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Event_e527bcc8();
    event Event_ab82b3e5();
    event Event_ef48e66f();
    event Event_ef951dba();
    event Event_5099dd6d();
    event Event_a80b2455();
    
    /// @custom:selector    0x755a11dc
    /// @custom:signature   Unresolved_755a11dc() public view returns (address)
    function Unresolved_755a11dc() public view returns (address) {
        if (0x02) {
            return (address(this).balance) / 0x02;
        }
    }
    
    /// @custom:selector    0x4e6630b0
    /// @custom:signature   Unresolved_4e6630b0() public view returns (uint256)
    function Unresolved_4e6630b0() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x4a376c97
    /// @custom:signature   Unresolved_4a376c97() public
    function Unresolved_4a376c97() public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        store_c = (0x01 * 0x01) | (uint248(store_c));
    }
    
    /// @custom:selector    0x93e84cd9
    /// @custom:signature   Unresolved_93e84cd9() public
    function Unresolved_93e84cd9() public {
        require(bytes1(store_c / 0x01));
        require(address(msg.sender) == (address(tx.origin)));
        address var_a = address(msg.sender);
        require(storage_map_d[var_a] > 0);
        var_a = address(msg.sender);
        require(!storage_map_d[var_a] < block.number);
        var_a = address(msg.sender);
        storage_map_d[var_a] = 0;
        var_a = address(msg.sender);
        storage_map_d[var_a] = 0;
        uint256 var_f = 0x14 + (0x20 + (0x20 + var_f));
        require(var_f.length < 0x20);
        require(unresolved_5c062d6c);
        require(0x02);
        require(!(((keccak256(var_i) / 0x01) % unresolved_5c062d6c) + 0x01) == (unresolved_5c062d6c / 0x02));
        require(0x02);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance / 0x02);
        emit Event_5099dd6d(address(this).balance / 0x02, address(msg.sender));
        if (0x02) {
            (bool success, bytes memory ret0) = address(store_e / 0x01).{ value: unresolved_c9e3af7e / 0x02 }Unresolved_ed88c68e(var_k); // call
            store_g = store_g + (unresolved_c9e3af7e / 0x02);
            emit Event_ab82b3e5(unresolved_c9e3af7e / 0x02, address(msg.sender));
            require(0x02);
        }
    }
    
    /// @custom:selector    0x667d5d22
    /// @custom:signature   Unresolved_667d5d22() public payable
    function Unresolved_667d5d22() public payable {
        require(bytes1(store_c / 0x01));
        require(address(msg.sender) == (address(tx.origin)));
        require(msg.value == unresolved_c9e3af7e);
        address var_a = address(msg.sender);
        storage_map_d[var_a] = block.number;
        var_a = address(msg.sender);
        storage_map_d[var_a] = msg.value;
        emit Event_a80b2455(msg.value, address(msg.sender));
    }
    
    /// @custom:selector    0xed88c68e
    /// @custom:signature   Unresolved_ed88c68e() public payable
    function Unresolved_ed88c68e() public payable {
        require(bytes1(store_c / 0x01));
        (bool success, bytes memory ret0) = address(store_e / 0x01).{ value: msg.value }Unresolved_ed88c68e(var_c); // call
        store_g = store_g + msg.value;
        emit Event_ef951dba(msg.value, address(store_e / 0x01), address(msg.sender));
    }
    
    /// @custom:selector    0xeb605e9f
    /// @custom:signature   Unresolved_eb605e9f(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_eb605e9f(address arg0) public view returns (bool) {
        address var_a = address(arg0);
        if (!storage_map_d[var_a] > 0) {
            return 0x01;
            return 0;
        }
    }
    
    /// @custom:selector    0xd191b336
    /// @custom:signature   Unresolved_d191b336(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d191b336(uint256 arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        unresolved_c9e3af7e = arg0;
        emit Event_ef48e66f(unresolved_c9e3af7e);
    }
    
    /// @custom:selector    0xd493b9ac
    /// @custom:signature   Unresolved_d493b9ac(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_d493b9ac(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(address(msg.sender) == (address(store_b / 0x01)));
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x38503f55
    /// @custom:signature   Unresolved_38503f55(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_38503f55(uint256 arg0) public {
        require(address(msg.sender) == (address(store_b / 0x01)));
        unresolved_5c062d6c = arg0;
        emit Event_e527bcc8(unresolved_5c062d6c);
    }
}