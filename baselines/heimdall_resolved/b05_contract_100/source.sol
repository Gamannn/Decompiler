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
    string public constant name = "Digital Humanity Token";
    string public constant symbol = "DHT";
    
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public totalSupply;
    address public contract_owner_address;
    uint256 public presalePeriod;
    uint256 public soldAmount_USD;
    address public affiliateAddress;
    uint256 public maxAmountPresale_USD;
    uint256 public start_sale;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        address var_a = msg.sender;
        require(!arg0 > storage_map_a[var_a]);
        var_a = msg.sender;
        if (!arg0 > storage_map_a[var_a]) {
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = arg1 + storage_map_a[var_a];
        emit Transfer(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x1f8e6fb3
    /// @custom:signature   transferSale(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function transferSale(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        require(address(arg0));
        address var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_a[var_a]) < storage_map_a[var_a]);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(address(arg1));
        address var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
        var_a = msg.sender;
        require(!arg2 > storage_map_a[var_a]);
        var_a = msg.sender;
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xa815119d
    /// @custom:signature   ETHBalance(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ETHBalance(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x46ff7eac
    /// @custom:signature   depositContrac(uint256 arg0) public payable returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function depositContrac(uint256 arg0) public payable returns (bool) {
        var_a = address(this);
        storage_map_a[var_a] = arg0;
        emit Approval(msg.sender, address(this), arg0);
        (bool success, bytes memory ret0) = address(this).transfer(arg0);
        return success;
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
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xfa89401a
    /// @custom:signature   refund(address arg0) public payable returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function refund(address arg0) public payable returns (bool) {
        require(0 < address(this).balance);
        address var_a = address(arg0);
        require(!block.timestamp > ((presalePeriod * 0x015180) + start_sale));
        require(block.timestamp > ((presalePeriod * 0x015180) + start_sale));
        require(storage_map_a[var_a] > 0);
        require(storage_map_a[var_a] > 0);
        var_a = address(arg0);
        require(!storage_map_a[var_a] > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - storage_map_a[var_a];
        var_a = address(contract_owner_address);
        require(!(storage_map_a[var_a] + storage_map_a[var_a]) < storage_map_a[var_a]);
        var_a = address(contract_owner_address);
        storage_map_a[var_a] = storage_map_a[var_a] + storage_map_a[var_a];
        var_a = address(arg0);
        storage_map_a[var_a] = 0;
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a];
        emit Approval(msg.sender, address(arg0), storage_map_a[var_a]);
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_a[var_a]);
        return 0x01;
        require(soldAmount_USD < maxAmountPresale_USD);
    }
}