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
    string public constant name = "SOFIN";
    uint256 public constant decimals = 18;
    string public constant symbol = "SOFIN";
    uint256 public constant token_creation_cap = 450000000000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_a;
    address public multiSigWallet;
    address public owner;
    uint256 public oneTokenInWei;
    uint256 public totalSupply;
    
    event Mint(address, uint256);
    event Approval(address, address, uint256);
    event MintFinished();
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   burn(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function burn(uint256 arg0) public view {
        require(arg0 > 0);
        address var_a = address(msg.sender);
        require(!arg0 > storage_map_a[var_a]);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(address(arg0)) == 0);
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xb597e784
    /// @custom:signature   setTokenPriceInWei(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTokenPriceInWei(uint256 arg0) public {
        require(address(owner / 0x01) == (address(msg.sender)));
        oneTokenInWei = arg0;
    }
    
    /// @custom:selector    0xf0dda65c
    /// @custom:signature   mintTokens(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mintTokens(address arg0, uint256 arg1) public {
        require(address(owner / 0x01) == (address(msg.sender)));
        require(arg1 == 0);
        require(arg1);
        require(((arg1 * 0x0de0b6b3a7640000) / arg1) == 0x0de0b6b3a7640000);
        require(!(totalSupply + (arg1 * 0x0de0b6b3a7640000)) < totalSupply);
        require(!0x01743b34e18439b502000000 < (totalSupply + (arg1 * 0x0de0b6b3a7640000)));
        address var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + (arg1 * 0x0de0b6b3a7640000);
        totalSupply = totalSupply + (arg1 * 0x0de0b6b3a7640000);
        emit Mint(address(arg0), arg1 * 0x0de0b6b3a7640000);
        emit Transfer(0, address(arg0), arg1 * 0x0de0b6b3a7640000);
        if (arg1 == 0) {
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!(address(arg1)) == 0);
        var_a = address(msg.sender);
        var_a = address(arg0);
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        var_a = address(arg1);
        require(!(storage_map_a[var_a] + arg2) < storage_map_a[var_a]);
        var_a = address(arg1);
        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
        require(!arg2 > storage_map_a[var_a]);
        var_a = address(msg.sender);
        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   decreaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function decreaseApproval(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!arg1 > storage_map_a[var_a]) {
            var_a = address(arg0);
            storage_map_a[var_a] = 0;
            var_a = address(arg0);
            emit Approval(address(msg.sender), address(arg0), storage_map_a[var_a]);
            return 0x01;
            if (!arg1 > storage_map_a[var_a]) {
                var_a = address(arg0);
                storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                var_a = address(arg0);
                emit Approval(address(msg.sender), address(arg0), storage_map_a[var_a]);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x4bb278f3
    /// @custom:signature   finalize() public
    function finalize() public {
        require(address(owner / 0x01) == (address(msg.sender)));
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        emit MintFinished();
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        require(address(owner / 0x01) == (address(msg.sender)));
        (bool success, bytes memory ret0) = address(multiSigWallet / 0x01).transfer(address(this).balance);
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
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   increaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseApproval(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(storage_map_a[var_a] + arg1) < storage_map_a[var_a]) {
            var_a = address(arg0);
            storage_map_a[var_a] = storage_map_a[var_a] + arg1;
            var_a = address(arg0);
            emit Approval(address(msg.sender), address(arg0), storage_map_a[var_a]);
            return 0x01;
        }
    }
}