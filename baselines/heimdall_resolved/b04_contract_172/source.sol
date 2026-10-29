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
    string public constant name = "dasabi.io DSBC";
    uint256 public constant decimals = 18;
    string public constant symbol = "DSBC";
    
    uint256 public CandyRate;
    mapping(bytes32 => bytes32) storage_map_h;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public totalRemainSupply;
    address public owner;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public ExchangeRate;
    uint256 public totalSupply;
    address public multisigAddress;
    bool public crowdsaleIsOpen;
    
    event Approval(address, address, uint256);
    event mintToken(address, uint256);
    event Transfer(address, address, uint256);
    event burnToken(address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_a[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_a[var_a] + arg1) > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        var_d = address(arg0);
        storage_map_b[var_d] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }adfepixw(); // call
        return 0x01;
    }
    
    /// @custom:selector    0x2f377902
    /// @custom:signature   Unresolved_2f377902(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_2f377902(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        crowdsaleIsOpen = (arg0 * 0x0100) | (uint248(crowdsaleIsOpen));
    }
    
    /// @custom:selector    0xf0dda65c
    /// @custom:signature   mintTokens(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mintTokens(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        var_a = address(arg0);
        require((storage_map_a[var_a] + arg1) > storage_map_a[var_a]);
        require(totalRemainSupply > arg1);
        totalRemainSupply = totalRemainSupply - arg1;
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        emit mintToken(address(arg0), arg1);
        emit Transfer(0, address(arg0), arg1);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(storage_map_a[var_a] > arg2);
        var_a = address(arg1);
        require((storage_map_a[var_a] + arg2) > storage_map_a[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0xc1a12d66
    /// @custom:signature   Unresolved_c1a12d66(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c1a12d66(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        crowdsaleIsOpen = (arg0 * 0x01) | (uint248(crowdsaleIsOpen));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xf9f92be4
    /// @custom:signature   blacklist(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function blacklist(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0xdb068e0e
    /// @custom:signature   setExchangeRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setExchangeRate(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        ExchangeRate = arg0;
    }
    
    /// @custom:selector    0x51cff8d9
    /// @custom:signature   withdraw(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdraw(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        multisigAddress = (address(arg0) * 0x01) | (uint96(multisigAddress));
        (bool success, bytes memory ret0) = address(multisigAddress / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x6d1b229d
    /// @custom:signature   burnTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burnTokens(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(msg.sender);
        require(storage_map_a[var_a] > arg0);
        totalRemainSupply = totalRemainSupply + arg0;
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg0;
        emit burnToken(address(msg.sender), arg0);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
}