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
    uint256 public constant MAX_USD_FUND = 5000000;
    uint256 public constant MAX_ETH_FUND = 10000000000000000000000;
    uint256 public constant MIN_USD_FUND = 100000;
    uint256 public constant KYC_USD_LMT = 15000;
    uint256 public constant TOKENS_PER_USD = 2;
    uint256 public constant USD_PER_ETH = 500;
    uint256 public constant START_DATE = 1523465678;
    uint256 public constant TOKENS_PER_ETH = 1000;
    uint256 public constant FUNDING_PERIOD = 15552000;
    uint256 public constant MAX_TOKENS = 10000000;
    uint256 public constant decimals = 18;
    uint256 public constant KYC_ETH_LMT = 30000000000000000000;
    uint256 public constant MIN_ETH_FUND = 200000000000000000000;
    
    uint256 public totalSupply;
    mapping(bytes32 => bytes32) storage_map_e;
    string public name;
    bool public __abortFuse;
    bytes32 store_b;
    address public deposito;
    address public fundWallet;
    bool public fundSucceeded;
    address public owner;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_k;
    uint256 public END_DATE;
    
    event ChangeOwnerTo(address);
    event ChangedOwner(address, address);
    event Approval(address, address, uint256);
    event FundsTransferred(address, uint256);
    event Refunded(address, uint256);
    event Transfer(address, address, uint256);
    event KYCAddress(address, bool);
    
    /// @custom:selector    0x4a5dddd2
    /// @custom:signature   proxyPurchase(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function proxyPurchase(address arg0) public view {
        require(!bytes1(store_b));
        require(!bytes1(__abortFuse));
        require(!block.timestamp > END_DATE);
        require(!block.timestamp > END_DATE);
        require(!bytes1(__abortFuse / 0x0100));
        require(!block.timestamp > END_DATE);
        require(msg.value > 0);
        address var_a = address(arg0);
        require(bytes1(storage_map_e[var_a]));
        require(!0x01f4);
        require(!0x01f4);
        require(0x0de0b6b3a7640000 > 0);
        if (0x0de0b6b3a7640000) {
            require(0x0de0b6b3a7640000);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x1e8480);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x07a120);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x0186a0);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x61a8);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x2710);
            require(!((msg.value * 0x01f4) / 0x0de0b6b3a7640000) < 0x1388);
        }
        require(0x01f4);
        require(((msg.value * 0x01f4) / 0x01f4) == msg.value);
        require(!block.timestamp < 0x5ace3dce);
        var_a = address(arg0);
        require(!(msg.value + storage_map_e[var_a]) < storage_map_e[var_a]);
        require(!(msg.value + storage_map_e[var_a]) > 0x01a055690d9db80000);
    }
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   destroy() public
    function destroy() public {
        require(!bytes1(store_b));
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(__abortFuse));
        require(!address(this).balance);
        selfdestruct(address(owner));
    }
    
    /// @custom:selector    0x4449307b
    /// @custom:signature   Unresolved_4449307b(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_4449307b(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(store_b));
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(__abortFuse));
        require(!block.timestamp > END_DATE);
        require(!block.timestamp > END_DATE);
        address var_a = address(arg0);
        storage_map_e[var_a] = arg1 | (uint248(storage_map_e[var_a]));
        emit KYCAddress(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x946d1480
    /// @custom:signature   ethToUsd(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ethToUsd(uint256 arg0) public pure returns (uint256) {
        require(!0x01f4);
        require(!0x01f4);
        require(0x0de0b6b3a7640000 > 0);
        require(0x0de0b6b3a7640000);
        return (arg0 * 0x01f4) / 0x0de0b6b3a7640000;
        require(0x01f4);
        require(((arg0 * 0x01f4) / 0x01f4) == arg0);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(bytes1(__abortFuse / 0x0100));
        var_a = address(msg.sender);
        require(!arg2 > storage_map_e[var_a]);
        var_a = address(msg.sender);
        require(!arg2 > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - arg2;
        var_a = address(arg0);
        require(!arg2 > storage_map_e[var_a]);
        uint256 var_c = arg2;
        emit Transfer(address(arg0), address(arg1), arg2);
        require(arg2);
        var_a = address(arg0);
        require(!arg2 > storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = storage_map_e[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_e[var_a]) < storage_map_e[var_a]);
        var_a = address(arg1);
        storage_map_e[var_a] = var_c + storage_map_e[var_a];
        require(!(address(deposito)) == (address(arg1)));
        store_b = uint248(store_b);
        return 0x01;
        uint256 var_d = 0;
        address var_e = address(msg.sender);
        uint256 var_f = arg2;
        require(address(deposito).code.length);
        (bool success, bytes memory ret0) = address(deposito).{ gas: gasleft() - 0x02c6, value: var_d ether }Unresolved_25fda176(var_e, var_f); // call
        require(var_g.length);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0x39f95e63
    /// @custom:signature   finaliseICO() public returns (bool)
    function finaliseICO() public returns (bool) {
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(!bytes1(__abortFuse));
        require(!block.timestamp > END_DATE);
        require(block.timestamp > END_DATE);
        require(!fundSucceeded < 0x0ad78ebc5ac6200000);
        __abortFuse = 0x0100 | (uint248(__abortFuse));
        emit FundsTransferred(address(fundWallet), address(this).balance);
        (bool success, bytes memory ret0) = address(fundWallet).transfer(address(this).balance);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0xa4c89322
    /// @custom:signature   ethToTokens(uint256 arg0) public pure
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ethToTokens(uint256 arg0) public pure {
        require(!0x01f4);
        require(!0x01f4);
        require(0x0de0b6b3a7640000 > 0);
        if (0x0de0b6b3a7640000) {
            require(0x0de0b6b3a7640000);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x1e8480);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x07a120);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x0186a0);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x61a8);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x2710);
            require(!((arg0 * 0x01f4) / 0x0de0b6b3a7640000) < 0x1388);
        }
        require(0x01f4);
        require(((arg0 * 0x01f4) / 0x01f4) == arg0);
    }
    
    /// @custom:selector    0xdc39d06d
    /// @custom:signature   transferAnyERC20Token(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transferAnyERC20Token(address arg0, uint256 arg1) public returns (bool) {
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        uint256 var_a = 0;
        address var_c = address(owner);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ gas: gasleft() - 0x02c6, value: var_a ether }many_msg_babbage(var_c); // call
        require(var_e.length);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0xa82776dd
    /// @custom:signature   etherContributed(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function etherContributed(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_k[var_b];
    }
    
    /// @custom:selector    0x63981b33
    /// @custom:signature   changedeposito(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changedeposito(address arg0) public returns (bool) {
        require(!bytes1(store_b));
        require(address(owner) == (address(msg.sender)));
        deposito = (uint96(deposito)) | (address(arg0));
        return 0x01;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   acceptOwnership() public returns (bool)
    function acceptOwnership() public returns (bool) {
        require(!bytes1(store_b));
        require(address(__abortFuse / 0x010000) == (address(msg.sender)));
        emit ChangedOwner(address(owner), address(__abortFuse / 0x010000));
        owner = (uint96(owner)) | (address(__abortFuse / 0x010000));
        return 0x01;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(store_b));
        require(bytes1(__abortFuse / 0x0100));
        var_a = address(arg0);
        storage_map_e[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xfa89401a
    /// @custom:signature   refund(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function refund(address arg0) public returns (bool) {
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(!bytes1(__abortFuse));
        require(!block.timestamp > END_DATE);
        require(block.timestamp > END_DATE);
        var_a = address(arg0);
        require(!storage_map_e[var_a] > storage_map_e[var_a]);
        emit Transfer(address(arg0), address(fundWallet), storage_map_e[var_a]);
        require(storage_map_e[var_a]);
        var_a = address(arg0);
        require(!storage_map_e[var_a] > storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = storage_map_e[var_a] - storage_map_e[var_a];
        var_a = address(fundWallet);
        require(!(storage_map_e[var_a] + storage_map_e[var_a]) < storage_map_e[var_a]);
        var_a = address(fundWallet);
        storage_map_e[var_a] = storage_map_e[var_a] + storage_map_e[var_a];
        var_a = address(arg0);
        storage_map_e[var_a] = 0;
        storage_map_e[var_a] = uint248(storage_map_e[var_a]);
        emit Refunded(address(arg0), storage_map_e[var_a]);
        require(!storage_map_e[var_a] > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(storage_map_e[var_a]);
        store_b = uint248(store_b);
        return 0x01;
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public returns (bool) {
        require(!bytes1(store_b));
        require(address(owner) == (address(msg.sender)));
        emit ChangeOwnerTo(address(arg0));
        __abortFuse = (uint96(__abortFuse)) | (0x010000 * (address(arg0)));
        return 0x01;
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(!bytes1(store_b));
        store_b = 0x01 | (uint248(store_b));
        require(bytes1(__abortFuse / 0x0100));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_e[var_a]);
        uint256 var_c = arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        require(arg1);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_e[var_a]);
        var_a = address(msg.sender);
        storage_map_e[var_a] = storage_map_e[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_e[var_a]) < storage_map_e[var_a]);
        var_a = address(arg0);
        storage_map_e[var_a] = var_c + storage_map_e[var_a];
        require(!(address(deposito)) == (address(arg0)));
        store_b = uint248(store_b);
        return 0x01;
        uint256 var_d = 0;
        address var_e = address(msg.sender);
        uint256 var_f = arg1;
        require(address(deposito).code.length);
        (bool success, bytes memory ret0) = address(deposito).{ gas: gasleft() - 0x02c6, value: var_d ether }Unresolved_25fda176(var_e, var_f); // call
        require(var_g.length);
        store_b = uint248(store_b);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_e[var_a];
    }
    
    /// @custom:selector    0x35a063b4
    /// @custom:signature   abort() public returns (bool)
    function abort() public returns (bool) {
        require(!bytes1(store_b));
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(__abortFuse / 0x0100));
        __abortFuse = uint248(__abortFuse);
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_e[var_a];
    }
    
    /// @custom:selector    0x8bace235
    /// @custom:signature   kycAddresses(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function kycAddresses(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_k[var_b]));
    }
    
    /// @custom:selector    0xbcecf667
    /// @custom:signature   usdToEth(uint256 arg0) public pure returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function usdToEth(uint256 arg0) public pure returns (uint256) {
        require(!arg0);
        require(arg0);
        require(((0x0de0b6b3a7640000 * arg0) / arg0) == 0x0de0b6b3a7640000);
        require(0x01f4 > 0);
        require(0x01f4);
        return (0x0de0b6b3a7640000 * arg0) / 0x01f4;
        require(!arg0);
    }
}