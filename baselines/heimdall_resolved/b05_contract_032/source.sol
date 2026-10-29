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
    uint256 public buy;
    mapping(bytes32 => bytes32) storage_map_g;
    mapping(bytes32 => bytes32) storage_map_h;
    string public name;
    bool public usersCanTrade;
    address public owner;
    bool public decimals;
    uint256 public totalSupply;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public sellPrice;
    uint256 store_d;
    
    event Burn(address, uint256);
    event Withdrawn(address, uint256);
    event Unlock(address, address, uint256);
    event Reward(address, address, uint256, string, uint256);
    event Transfer(address, address, uint256);
    event Frozen(address, bool);
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        require(address(msg.sender) == (address(owner / 0x01)));
        var_d = address(arg0);
        storage_map_c[var_d] = arg1;
        require(!0x01);
        return 0;
        address var_g = address(msg.sender);
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: 0 ether }adfepixw(); // call
        return 0x01;
    }
    
    /// @custom:selector    0xf3fef3a3
    /// @custom:signature   withdraw(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdraw(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
        emit Withdrawn(address(arg0), arg1);
    }
    
    /// @custom:selector    0x8d60e30b
    /// @custom:signature   Unresolved_8d60e30b(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_8d60e30b(address arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg3)) / 0x20) * 0x20));
        require(!(address(arg0)) == 0);
        address var_d = address(msg.sender);
        require(!bytes1(storage_map_c[var_d] / 0x01));
        require(!(address(msg.sender).balance) < store_d);
        var_d = address(msg.sender);
        require(!bytes1(storage_map_c[var_d] / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        var_d = address(msg.sender);
        require(!storage_map_c[var_d] < ((store_d - (address(msg.sender).balance)) * sellPrice));
        var_d = address(this);
        storage_map_c[var_d] = storage_map_c[var_d] + ((store_d - (address(msg.sender).balance)) * sellPrice);
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] - ((store_d - (address(msg.sender).balance)) * sellPrice);
        require(sellPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice);
        emit Transfer(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * sellPrice);
        require(arg2);
        var_d = address(msg.sender);
        require(!storage_map_c[var_d] < arg1);
        var_d = address(arg0);
        require((storage_map_c[var_d] + arg1) > storage_map_c[var_d]);
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] - arg1;
        var_d = address(arg0);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        var_d = address(msg.sender);
        require(!(uint32(storage_map_c[var_d] / 0x01)) == 0);
        var_d = address(msg.sender);
        storage_map_c[var_d] = (uint32((storage_map_c[var_d] / 0x01) + 0x01) * 0x01) | (uint224(storage_map_c[var_d]));
        var_d = address(msg.sender);
        storage_map_c[var_d] = storage_map_c[var_d] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        require(!bytes1(var_a.length));
        emit Reward(address(msg.sender), address(arg0), arg1, (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + var_a))))) - var_a, block.timestamp, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_m));
        emit Reward(address(msg.sender), address(arg0), arg1, (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + var_a))))) - var_a, block.timestamp, var_a.length);
        require(!(address(arg0)) == 0);
        var_d = address(msg.sender);
        require(!bytes1(storage_map_c[var_d] / 0x01));
        var_d = address(msg.sender);
        require(!storage_map_c[var_d] < arg1);
        var_d = address(arg0);
        require((storage_map_c[var_d] + arg1) > storage_map_c[var_d]);
        require(sellPrice);
        require(store_d > (((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!arg2 > storage_map_g[var_a]);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        require(!(address(arg1)) == 0);
        var_a = address(arg0);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        require(!storage_map_g[var_a] < arg2);
        var_a = address(arg1);
        require((storage_map_g[var_a] + arg2) > storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        var_a = address(arg1);
        storage_map_g[var_a] = storage_map_g[var_a] + arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0xe4849b32
    /// @custom:signature   sell(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function sell(uint256 arg0) public returns (uint256) {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg0);
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + arg0;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg0;
        require(sellPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg0 / sellPrice);
        emit Transfer(address(msg.sender), address(this), arg0);
        return arg0 / sellPrice;
        require(sellPrice);
        require(store_d > (arg0 / sellPrice));
    }
    
    /// @custom:selector    0xf58d3321
    /// @custom:signature   Unresolved_f58d3321(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_f58d3321(uint256 arg0) public {
        usersCanTrade = (arg0 * 0x0100) | (uint248(usersCanTrade));
    }
    
    /// @custom:selector    0xaab60ebc
    /// @custom:signature   totalLockedRewardsOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function totalLockedRewardsOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xbf120ae5
    /// @custom:signature   Unresolved_bf120ae5(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_bf120ae5(address arg0, uint256 arg1) public {
        require(arg1);
        require(!arg1);
        address var_a = address(msg.sender);
        require(bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Frozen(address(arg0), arg1);
        var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Frozen(address(arg0), arg1);
        if (arg1) {
            if (arg1) {
                var_a = address(arg0);
                storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
                emit Frozen(address(arg0), arg1);
            }
        }
    }
    
    /// @custom:selector    0x1631eb07
    /// @custom:signature   unlockReward(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function unlockReward(address arg0, uint256 arg1) public {
        address var_a = address(arg0);
        require(storage_map_g[var_a] > arg1);
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        require(!arg1 == 0);
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < ((store_d - (address(msg.sender).balance)) * sellPrice));
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + ((store_d - (address(msg.sender).balance)) * sellPrice);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - ((store_d - (address(msg.sender).balance)) * sellPrice);
        require(sellPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice);
        emit Transfer(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * sellPrice);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Unlock(address(arg0), address(msg.sender), arg1);
        require(sellPrice);
        require(store_d > (((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice));
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Unlock(address(arg0), address(msg.sender), arg1);
        var_a = address(msg.sender);
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - storage_map_g[var_a];
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - storage_map_g[var_a];
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + storage_map_g[var_a];
        emit Unlock(address(arg0), address(msg.sender), storage_map_g[var_a]);
    }
    
    /// @custom:selector    0x15490ebb
    /// @custom:signature   transferReward(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferReward(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < ((store_d - (address(msg.sender).balance)) * sellPrice));
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + ((store_d - (address(msg.sender).balance)) * sellPrice);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - ((store_d - (address(msg.sender).balance)) * sellPrice);
        require(sellPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice);
        emit Transfer(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * sellPrice);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        require(sellPrice);
        require(store_d > (((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice));
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
    }
    
    /// @custom:selector    0x429b62e5
    /// @custom:signature   admins(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function admins(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0x4b0bddd2
    /// @custom:signature   Unresolved_4b0bddd2(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4b0bddd2(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
    }
    
    /// @custom:selector    0xc91d956c
    /// @custom:signature   setMinBalance(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMinBalance(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        store_d = arg0;
    }
    
    /// @custom:selector    0xed9beb05
    /// @custom:signature   Unresolved_ed9beb05(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_ed9beb05(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        usersCanTrade = (arg0 * 0x010000) | (uint248(usersCanTrade));
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_g[var_a] = arg1;
        return 0x01;
    }
    
    /// @custom:selector    0xb2aa9f0f
    /// @custom:signature   increaseTotalSupply(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseTotalSupply(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        totalSupply = totalSupply + arg1;
        emit Transfer(0, address(owner / 0x01), arg1);
        emit Transfer(address(owner / 0x01), address(arg0), arg1);
    }
    
    /// @custom:selector    0x559f05dc
    /// @custom:signature   canTrade(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function canTrade(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
    
    /// @custom:selector    0x15c32297
    /// @custom:signature   Unresolved_15c32297(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_15c32297(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
    }
    
    /// @custom:selector    0x40a57cb8
    /// @custom:signature   Unresolved_40a57cb8(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_40a57cb8(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(arg0);
        storage_map_g[var_a] = (arg1 * 0x01) | (uint248(storage_map_g[var_a]));
    }
    
    /// @custom:selector    0x63a846f8
    /// @custom:signature   admin(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function admin(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        address var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg0);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg0;
        totalSupply = totalSupply - arg0;
        emit Burn(address(msg.sender), arg0);
        return 0x01;
    }
    
    /// @custom:selector    0x8d995f94
    /// @custom:signature   transferAndFreeze(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferAndFreeze(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require((bytes1(storage_map_g[var_a] / 0x01)) == 0x01);
        require(!(address(arg0)) == 0);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_g[var_a] + arg1) > storage_map_g[var_a]);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        require(0x01);
        require(0x01);
        require(bytes1(usersCanTrade / 0x0100));
        var_a = address(arg0);
        storage_map_g[var_a] = (0x01 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Frozen(address(arg0), 0x01);
        var_a = address(msg.sender);
        require(bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(arg0);
        storage_map_g[var_a] = (0x01 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Frozen(address(arg0), 0x01);
        require(0x01);
        var_a = address(arg0);
        storage_map_g[var_a] = (0x01 * 0x01) | (uint248(storage_map_g[var_a]));
        emit Frozen(address(arg0), 0x01);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(!(address(msg.sender).balance) < store_d);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        require(bytes1(usersCanTrade / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < ((store_d - (address(msg.sender).balance)) * sellPrice));
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] + ((store_d - (address(msg.sender).balance)) * sellPrice);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - ((store_d - (address(msg.sender).balance)) * sellPrice);
        require(sellPrice);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice);
        emit Transfer(address(msg.sender), address(this), (store_d - (address(msg.sender).balance)) * sellPrice);
        require(!(address(arg0)) == 0);
        var_a = address(msg.sender);
        require(!bytes1(storage_map_g[var_a] / 0x01));
        var_a = address(msg.sender);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(arg0);
        require((storage_map_g[var_a] + arg1) > storage_map_g[var_a]);
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        require(sellPrice);
        require(store_d > (((store_d - (address(msg.sender).balance)) * sellPrice) / sellPrice));
        require(!bytes1(usersCanTrade / 0x010000));
    }
    
    /// @custom:selector    0xd0516650
    /// @custom:signature   frozen(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function frozen(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_h[var_b] / 0x01));
    }
    
    /// @custom:selector    0xd75b363f
    /// @custom:signature   userRewardCount(address arg0, address arg1) public view returns (uint32)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function userRewardCount(address arg0, address arg1) public view returns (uint32) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return uint32(storage_map_h[var_b] / 0x01);
    }
    
    /// @custom:selector    0x79cc6790
    /// @custom:signature   burnFrom(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function burnFrom(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(arg0);
        require(!storage_map_g[var_a] < arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(msg.sender);
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        totalSupply = totalSupply - arg1;
        emit Burn(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xa5fb929a
    /// @custom:signature   userRewarderCount(address arg0) public view returns (uint32)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function userRewarderCount(address arg0) public view returns (uint32) {
        address var_b = address(arg0);
        return uint32(storage_map_h[var_b] / 0x01);
    }
    
    /// @custom:selector    0x05fefda7
    /// @custom:signature   setPrices(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setPrices(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        sellPrice = arg0;
        buy = arg1;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xd15ee9ff
    /// @custom:signature   Unresolved_d15ee9ff(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d15ee9ff(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        usersCanTrade = (arg0 * 0x01) | (uint248(usersCanTrade));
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
    
    /// @custom:selector    0x6f58659b
    /// @custom:signature   totalRewardIssuedOut(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function totalRewardIssuedOut(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xb5a1a64b
    /// @custom:signature   lockedRewardsOf(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function lockedRewardsOf(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0xcc5cab33
    /// @custom:signature   userRewarders(address arg0, uint32 arg1) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint32", "bytes4", "int32"]
    function userRewarders(address arg0, uint32 arg1) public view returns (address) {
        address var_b = address(arg0);
        var_b = uint32(arg1);
        return address(storage_map_h[var_b] / 0x01);
    }
}