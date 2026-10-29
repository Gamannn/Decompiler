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
    uint256 public cap;
    mapping(bytes32 => bytes32) storage_map_h;
    bytes32 store_k;
    string public name;
    address public owner;
    uint256 public startTime;
    uint256 public weiRaised;
    uint256 public totalSupply;
    uint256 public endTime;
    uint256 public price;
    string public symbol;
    bool public paused;
    
    event Pause();
    event Approval(address, address, uint256);
    event Unpause();
    event Price(uint256);
    event Transfer(address, address, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   destroy() public
    function destroy() public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        selfdestruct(address(owner / 0x0100));
    }
    
    /// @custom:selector    0x4f73f1f8
    /// @custom:signature   withdrawToAdress(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdrawToAdress(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        require(!(address(arg0)) == 0);
        require(!(address(this).balance) < arg1);
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1);
    }
    
    /// @custom:selector    0xec8ac4d8
    /// @custom:signature   buyTokens(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function buyTokens(address arg0) public view {
        require(!bytes1(paused / 0x01));
        require(!(address(arg0)) == 0);
        require(block.timestamp < startTime);
        require(!(weiRaised + msg.value) < weiRaised);
        require(block.timestamp < startTime);
        require(block.timestamp < startTime);
        require(!block.timestamp < startTime);
        require(price);
        require(msg.value == 0);
        require(!msg.value == 0);
        if (!(weiRaised + msg.value) < weiRaised) {
            require(!(weiRaised + msg.value) < weiRaised);
            require(block.timestamp > endTime);
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!bytes1(paused / 0x01));
        require(!(address(arg1)) == 0);
        var_a = address(msg.sender);
        var_a = address(arg0);
        require(!arg2 > storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = storage_map_h[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_h[var_a] + arg2) < storage_map_h[var_a]);
        var_a = address(arg1);
        storage_map_h[var_a] = storage_map_h[var_a] + arg2;
        require(!arg2 > storage_map_h[var_a]);
        var_a = address(msg.sender);
        storage_map_h[var_a] = storage_map_h[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x6a5bbc1d
    /// @custom:signature   withdrawToOwner(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdrawToOwner(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        require(!(address(this).balance) < arg0);
        (bool success, bytes memory ret0) = address(owner / 0x0100).transfer(arg0);
    }
    
    /// @custom:selector    0x40c10f19
    /// @custom:signature   mint(address arg0, uint256 arg1) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mint(address arg0, uint256 arg1) public view {
        require(address(msg.sender) == (address(owner / 0x0100)));
        if (!(totalSupply + arg1) < totalSupply) {
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(paused / 0x01));
        require(arg1 == 0);
        var_a = address(arg0);
        require(storage_map_h[var_a] == 0);
        var_a = address(arg0);
        storage_map_h[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        owner = (address(arg0) * 0x0100) | (uint96(owner));
        emit OwnershipTransferred(address(owner / 0x0100), address(arg0));
    }
    
    /// @custom:selector    0xf5074f41
    /// @custom:signature   destroyAndSend(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function destroyAndSend(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        selfdestruct(address(arg0));
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   increaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseApproval(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(paused / 0x01));
        var_a = address(arg0);
        if (!(storage_map_h[var_a] + arg1) < storage_map_h[var_a]) {
            var_a = address(arg0);
            storage_map_h[var_a] = storage_map_h[var_a] + arg1;
            var_a = address(arg0);
            emit Approval(address(msg.sender), address(arg0), storage_map_h[var_a]);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   pause() public
    function pause() public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        require(!bytes1(paused / 0x01));
        paused = (0x01 * 0x01) | (uint248(paused));
        emit Pause();
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(paused / 0x01));
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_h[var_a]);
        var_a = address(msg.sender);
        storage_map_h[var_a] = storage_map_h[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_h[var_a] + arg1) < storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = storage_map_h[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x800edb9d
    /// @custom:signature   changeCap(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeCap(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        require(arg0 > 0);
        cap = arg0;
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   decreaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function decreaseApproval(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(paused / 0x01));
        var_a = address(arg0);
        require(!arg1 > storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = 0;
        var_a = address(arg0);
        emit Approval(address(msg.sender), address(arg0), storage_map_h[var_a]);
        return 0x01;
        require(!arg1 > storage_map_h[var_a]);
        var_a = address(arg0);
        storage_map_h[var_a] = storage_map_h[var_a] - arg1;
        var_a = address(arg0);
        emit Approval(address(msg.sender), address(arg0), storage_map_h[var_a]);
        return 0x01;
    }
    
    /// @custom:selector    0x17ffc320
    /// @custom:signature   reclaimToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function reclaimToken(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        uint256 var_a = 0;
        address var_c = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }balanceOf(var_c); // call
        store_k = var_d.length;
        var_a = 0;
        var_c = address(owner / 0x0100);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        store_k = 0;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_h[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_h[var_a];
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   unpause() public
    function unpause() public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        require(bytes1(paused / 0x01));
        paused = (0 * 0x01) | (uint248(paused));
        emit Unpause();
    }
    
    /// @custom:selector    0xa2b40d19
    /// @custom:signature   changePrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changePrice(uint256 arg0) public {
        require(address(msg.sender) == (address(owner / 0x0100)));
        price = arg0;
        emit Price(price);
    }
}