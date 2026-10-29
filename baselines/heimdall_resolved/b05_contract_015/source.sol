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
    string public symbol;
    uint256 public bonusPct;
    mapping(bytes32 => bytes32) storage_map_e;
    string public name;
    uint256 public totalSupply;
    address public owner;
    address public newOwner;
    bool public decimals;
    uint256 public ethPerToken;
    mapping(bytes32 => bytes32) storage_map_c;
    bool public crowdsaleEnabled;
    uint256 public bonusMinEth;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        require(!arg0 > storage_map_c[var_a]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_c[var_a] + arg1) < storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] + arg1;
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
        storage_map_e[var_d] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   withdraw(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdraw(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > 0);
        require(!arg0 > (address(this).balance));
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer(arg0);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(arg0);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(msg.sender);
        require(!arg2 > storage_map_c[var_a]);
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_c[var_a] + arg2) < storage_map_c[var_a]);
        var_a = address(arg1);
        storage_map_c[var_a] = storage_map_c[var_a] + arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x01447eba
    /// @custom:signature   disableCrowdsale() public
    function disableCrowdsale() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        crowdsaleEnabled = (0 * 0x01) | (uint248(crowdsaleEnabled));
    }
    
    /// @custom:selector    0x349c1ee3
    /// @custom:signature   enableCrowdsale() public
    function enableCrowdsale() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        crowdsaleEnabled = (0x01 * 0x01) | (uint248(crowdsaleEnabled));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x037c99b0
    /// @custom:signature   setBonus(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setBonus(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        bonusMinEth = arg1;
        bonusPct = arg0;
    }
    
    /// @custom:selector    0x6a61e5fc
    /// @custom:signature   setTokenPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTokenPrice(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        ethPerToken = arg0;
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   transferAnyERC20Token(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferAnyERC20Token(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_b = address(owner / 0x01);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   acceptOwnership() public
    function acceptOwnership() public {
        require(address(msg.sender) == (address(newOwner / 0x01)));
        emit OwnershipTransferred(address(owner / 0x01), address(newOwner / 0x01));
        owner = (address(newOwner / 0x01) * 0x01) | (uint96(owner));
        newOwner = 0 | (uint96(newOwner));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_c[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        newOwner = (address(arg0) * 0x01) | (uint96(newOwner));
    }
}