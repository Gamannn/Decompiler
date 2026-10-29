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
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_h;
    mapping(bytes32 => bytes32) storage_map_e;
    string public name;
    uint256 public totalSupply;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public decimals;
    address public owner;
    uint256 public sellPrice;
    mapping(bytes32 => bytes32) storage_map_k;
    uint256 public buyPrice;
    
    event Burn(address, uint256);
    event Approval(address, address, uint256);
    event FrozenFunds(address, bool);
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public returns (bool) {
        address var_a = msg.sender;
        require(!arg0 > storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        totalSupply = totalSupply - arg0;
        emit Burn(msg.sender, arg0);
        return 0x01;
    }
    
    /// @custom:selector    0xa6f2ae3a
    /// @custom:signature   buy() public payable
    function buy() public payable {
        require(buyPrice);
        require(address(msg.sender));
        address var_a = address(this);
        require(!(msg.value / buyPrice) > storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!(storage_map_b[var_a] + (msg.value / buyPrice)) < storage_map_b[var_a]);
        var_a = address(this);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(this);
        storage_map_b[var_a] = storage_map_b[var_a] - (msg.value / buyPrice);
        var_a = address(msg.sender);
        storage_map_b[var_a] = (msg.value / buyPrice) + storage_map_b[var_a];
        emit Transfer(address(this), address(msg.sender), msg.value / buyPrice);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        require(!(storage_map_b[var_a] + arg1) < storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(uint256 arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(uint256 arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg2  + 0x1f) / 0x20)));
        var_d = address(arg0);
        storage_map_e[var_d] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        require(!0x01);
        return 0;
        address var_g = msg.sender;
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   burnFrom(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function burnFrom(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!arg1 > storage_map_b[var_a]);
        var_a = msg.sender;
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = msg.sender;
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        totalSupply = totalSupply - arg1;
        emit Burn(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = msg.sender;
        require(!arg2 > storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!arg2 > storage_map_b[var_a]);
        var_a = address(arg1);
        require(!(storage_map_b[var_a] + arg2) < storage_map_b[var_a]);
        var_a = address(arg0);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg1);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        var_a = address(arg1);
        storage_map_b[var_a] = arg2 + storage_map_b[var_a];
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   setPrices(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setPrices(uint256 arg0, uint256 arg1) public {
        require(msg.sender == (address(owner)));
        sellPrice = arg0;
        buyPrice = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x79c65068
    /// @custom:signature   mintToken(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mintToken(address arg0, uint256 arg1) public {
        require(msg.sender == (address(owner)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 + storage_map_b[var_a];
        totalSupply = arg1 + totalSupply;
        emit Transfer(0, address(this), arg1);
        emit Transfer(address(this), address(arg0), arg1);
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   sell(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function sell(uint256 arg0) public {
        require(!address(this).balance < (arg0 * sellPrice));
        require(address(this));
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_b[var_a]);
        var_a = address(this);
        require(!(storage_map_b[var_a] + arg0) < storage_map_b[var_a]);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(this);
        require(!bytes1(storage_map_b[var_a]));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg0;
        var_a = address(this);
        storage_map_b[var_a] = arg0 + storage_map_b[var_a];
        emit Transfer(address(msg.sender), address(this), arg0);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 * sellPrice);
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   symbol() public view returns (string memory)
    function symbol() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_j)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j)))) / 0x02) {
            if (0x1f < (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02)) {
                var_c = 0x02;
                if ((var_a + 0x20) + (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xe724529c
    /// @custom:signature   Unresolved_e724529c(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_e724529c(address arg0, uint256 arg1) public {
        require(msg.sender == (address(owner)));
        address var_a = address(arg0);
        storage_map_b[var_a] = arg1 | (uint248(storage_map_b[var_a]));
        emit FrozenFunds(address(arg0), arg1);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xb414d4b6
    /// @custom:signature   frozenAccount(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function frozenAccount(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b]));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        owner = (address(arg0)) | (uint96(owner));
    }
}