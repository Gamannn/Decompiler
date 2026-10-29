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
    mapping(bytes32 => bytes32) storage_map_h;
    bool public isOwner;
    uint256 public rate;
    uint256 public minInvestment;
    uint256 public totalInvested;
    address public loaner;
    bytes32 store_a;
    uint256 public getLoanSize;
    mapping(bytes32 => bytes32) storage_map_b;
    bool public decimals;
    uint256 public totalSupply;
    uint256 public withdrawalSize;
    bytes32 store_n;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event Approval(address, address, uint256);
    event DebtReturned(address, uint256);
    event Loan(address, uint256);
    event Transfer(address, address, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   name() public view returns (string memory)
    function name() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (((!bytes1(store_a)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
            if (0x1f < (store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                var_c = 0x0a;
                if ((var_a + 0x20) + (store_a & (((!store_a) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x39509351
    /// @custom:signature   increaseAllowance(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseAllowance(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!((arg1 + storage_map_d[var_a]) < storage_map_d[var_a]), "SafeMath: addition overflow");
        require(!(!address(msg.sender)), "ERC20: approve to the zero address");
        require(!(!address(arg0)), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        emit Approval(address(msg.sender), address(arg0), arg1 + storage_map_d[var_a]);
        return 0x01;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!(!address(msg.sender)), "SafeMath: subtraction overflow");
        require(!(!address(arg0)), "SafeMath: subtraction overflow");
        address var_a = address(msg.sender);
        require(!(arg1 > storage_map_d[var_a]), "SafeMath: subtraction overflow");
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        var_a = address(arg0);
        require(!((arg1 + storage_map_d[var_a]) < storage_map_d[var_a]), "SafeMath: addition overflow");
        var_a = address(arg0);
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x2e1a7d4d
    /// @custom:signature   withdraw(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function withdraw(uint256 arg0) public {
        require(rate > 0, "");
        require(rate, "");
        require(!(!arg0 / rate), "");
        require(!(!arg0 / rate), "");
        require((0x02 * (arg0 / rate)) / (arg0 / rate) == 0x02, "");
        require(!((0x02 * (arg0 / rate)) > withdrawalSize), "");
        address var_d = address(msg.sender);
        require(!(storage_map_h[var_d] < arg0), "");
        (bool success, bytes memory ret0) = address(msg.sender).transfer(0x02 * (arg0 / rate));
        require(!((0x02 * (arg0 / rate)) > withdrawalSize), "SafeMath: subtraction overflow");
        withdrawalSize = withdrawalSize - (0x02 * (arg0 / rate));
        require(address(msg.sender));
        var_d = address(msg.sender);
        require(!arg0 > storage_map_h[var_d]);
        require(!(arg0 > totalSupply), "SafeMath: subtraction overflow");
    }
    
    /// @custom:selector    0xa457c2d7
    /// @custom:signature   decreaseAllowance(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function decreaseAllowance(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        require(!(arg1 > storage_map_d[var_a]), "SafeMath: subtraction overflow");
        require(!(!address(msg.sender)), "ERC20: approve to the zero address");
        require(!(!address(arg0)), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        emit Approval(address(msg.sender), address(arg0), storage_map_d[var_a] - arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public {
        require(!(!address(arg0)), "SafeMath: subtraction overflow");
        require(!(!address(arg1)), "SafeMath: subtraction overflow");
        address var_a = address(arg0);
        require(!(arg2 > storage_map_d[var_a]), "SafeMath: subtraction overflow");
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        var_a = address(arg1);
        require(!((arg2 + storage_map_d[var_a]) < storage_map_d[var_a]), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xf4027274
    /// @custom:signature   setLoaner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setLoaner(address arg0) public {
        require(!(!msg.sender == (address(isOwner))), "Ownable: caller is not the owner");
        loaner = (address(arg0)) | (uint96(loaner));
    }
    
    /// @custom:selector    0xd0febe4c
    /// @custom:signature   buyTokens() public view
    function buyTokens() public view {
        require(msg.value > minInvestment, "SafeMath: multiplication overflow");
        require(msg.value, "SafeMath: multiplication overflow");
        require(msg.value, "SafeMath: multiplication overflow");
        require(((rate * msg.value) / msg.value) == rate, "SafeMath: multiplication overflow");
        require(!(!address(msg.sender)), "SafeMath: addition overflow");
        require(!(((rate * msg.value) + totalSupply) < totalSupply), "SafeMath: addition overflow");
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   symbol() public view returns (string memory)
    function symbol() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_n & (((!bytes1(store_n)) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) + 0x1f) / 0x20)));
        if (!(store_n & (((!store_n) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff)) / 0x02) {
            if (0x1f < (store_n & (((!store_n) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02)) {
                var_c = 0x0b;
                if ((var_a + 0x20) + (store_n & (((!store_n) * 0x0100) + 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x365a5306
    /// @custom:signature   loan(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function loan(uint256 arg0) public {
        require(msg.sender == (address(loaner)), "");
        require(!(arg0 > getLoanSize), "");
        (bool success, bytes memory ret0) = address(loaner).transfer(arg0);
        require(!(arg0 > getLoanSize), "SafeMath: subtraction overflow");
        getLoanSize = getLoanSize - arg0;
        emit Loan(address(loaner), arg0);
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   renounceOwnership() public
    function renounceOwnership() public {
        require(!(!msg.sender == (address(isOwner))), "Ownable: caller is not the owner");
        emit OwnershipTransferred(address(isOwner), 0);
        isOwner = uint96(isOwner);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!(!address(msg.sender)), "ERC20: approve to the zero address");
        require(!(!address(arg0)), "ERC20: approve to the zero address");
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(!(!msg.sender == (address(isOwner))), "Ownable: caller is not the owner");
        require(!(!address(arg0)), "Ownable: new owner is the zero address");
        emit OwnershipTransferred(address(isOwner), address(arg0));
        isOwner = (address(arg0)) | (uint96(isOwner));
    }
    
    /// @custom:selector    0x2baabddf
    /// @custom:signature   returnDebt() public payable
    function returnDebt() public payable {
        withdrawalSize = msg.value + withdrawalSize;
        emit DebtReturned(msg.sender, msg.value);
    }
}