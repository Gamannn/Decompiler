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
    string public constant name = "AIgatha Token";
    uint256 public constant decimals = 18;
    string public constant symbol = "ATH";
    
    uint256 public startDate;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public totalSupply;
    bool public transferable;
    mapping(bytes32 => bytes32) storage_map_b;
    address public owner;
    address public wallet;
    bool public extended;
    uint256 public saleCap;
    uint256 public endDate;
    uint256 public weiRaised;
    uint256 public threshold;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    event PreICOTokenPushed(address, uint256);
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(arg1 == 0);
        var_d = address(arg0);
        require(storage_map_a[var_d] == 0);
        var_d = address(arg0);
        storage_map_a[var_d] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }adfepixw(); // call
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        require(bytes1(transferable / 0x01));
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_b[var_a] + arg2) < storage_map_b[var_a]);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xb753a98c
    /// @custom:signature   push(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function push(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(wallet / 0x01);
        require(!storage_map_b[var_a] < arg1);
        var_a = address(wallet / 0x01);
        if (!arg1 > storage_map_b[var_a]) {
            var_a = address(wallet / 0x01);
            storage_map_b[var_a] = storage_map_b[var_a] - arg1;
            var_a = address(arg0);
            if (!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]) {
                var_a = address(arg0);
                storage_map_b[var_a] = storage_map_b[var_a] + arg1;
                emit PreICOTokenPushed(address(arg0), arg1);
            }
        }
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(wallet / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xb52e0dc8
    /// @custom:signature   getRateAt(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getRateAt(uint256 arg0) public view returns (uint256) {
        if (!arg0 < startDate) {
            return 0;
            if (!arg0 < (startDate + 0x13c680)) {
                return 0x2710;
                return 0x2904;
            }
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(arg1 == 0);
        var_a = address(arg0);
        require(storage_map_b[var_a] == 0);
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xe72b6091
    /// @custom:signature   extendSaleTime() public
    function extendSaleTime() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(block.timestamp < startDate);
        require(block.timestamp < startDate);
        require(block.timestamp < startDate);
        require(!bytes1(extended / 0x01));
        var_a = 0xbeef;
        require((saleCap - storage_map_b[var_a]) < threshold);
        extended = (0x01 * 0x01) | (uint248(extended));
        endDate = endDate + 0x4f1a00;
        var_a = 0xbeef;
        require(!storage_map_b[var_a] > 0);
        if (block.timestamp > endDate) {
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        if (address(arg0) == 0) {
            owner = (address(arg0) * 0x01) | (uint96(owner));
        }
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        address var_a = address(msg.sender);
        if (!arg0 > storage_map_b[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(bytes1(transferable / 0x01));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   burnFrom(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function burnFrom(address arg0, uint256 arg1) public {
        var_a = address(msg.sender);
        if (!arg1 > storage_map_b[var_a]) {
            var_a = address(msg.sender);
            storage_map_b[var_a] = storage_map_b[var_a] - arg1;
            var_a = address(arg0);
            if (!arg1 > storage_map_b[var_a]) {
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x5c658165
    /// @custom:signature   allowed(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowed(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x4bb278f3
    /// @custom:signature   finalize() public
    function finalize() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(block.timestamp < startDate);
        require(block.timestamp < startDate);
        require(block.timestamp < startDate);
        address var_a = address(wallet / 0x01);
        require(!(storage_map_b[var_a] + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = address(wallet / 0x01);
        storage_map_b[var_a] = storage_map_b[var_a] + storage_map_b[var_a];
        var_a = 0xbeef;
        storage_map_b[var_a] = 0;
        transferable = (0x01 * 0x01) | (uint248(transferable));
        var_a = 0xbeef;
        require(!storage_map_b[var_a] > 0);
        if (block.timestamp > endDate) {
        }
    }
}