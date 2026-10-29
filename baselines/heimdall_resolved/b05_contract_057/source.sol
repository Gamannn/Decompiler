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
    address public _premine;
    uint256 public _frozenTokens;
    uint256 public totalSupply;
    uint256 public _tokePerEth;
    bool public decimals;
    address public _devFeesAddr;
    bytes32 store_k;
    mapping(bytes32 => bytes32) storage_map_n;
    string public name;
    bool public _coldStorage;
    mapping(bytes32 => bytes32) storage_map_b;
    address public _dev;
    uint256 public getLifeVal;
    address public _owner;
    uint256 store_l;
    mapping(bytes32 => bytes32) storage_map_d;
    string public symbol;
    uint256 public _circulatingSupply;
    
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0x85c15d9a
    /// @custom:signature   exchangeRates(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function exchangeRates(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0xbe45fd62
    /// @custom:signature   Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_be45fd62(address arg0, uint256 arg1, uint256 arg2) public {
        address var_d = address(msg.sender);
        require(!storage_map_d[var_d] < arg1);
        require(!(address(arg0)) == (address(this)));
        require(address(arg0).code.length == 0);
        var_d = address(msg.sender);
        require(!arg1 > storage_map_d[var_d]);
        var_d = address(msg.sender);
        storage_map_d[var_d] = storage_map_d[var_d] - arg1;
        var_d = address(arg0);
        require(!(storage_map_d[var_d] + arg1) < storage_map_d[var_d]);
        var_d = address(arg0);
        storage_map_d[var_d] = storage_map_d[var_d] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        var_d = address(arg0);
        require(bytes1(storage_map_d[var_d] / 0x01));
        address var_g = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_2aeacd4a(var_g); // call
        require(0x01);
        require(!bytes1(_coldStorage / 0x01));
        require(!(_frozenTokens + arg1) < _frozenTokens);
        _frozenTokens = _frozenTokens + arg1;
        var_d = address(msg.sender);
        require(!arg1 > storage_map_d[var_d]);
    }
    
    /// @custom:selector    0xd34dd1f0
    /// @custom:signature   safeWithdrawal(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function safeWithdrawal(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(_owner / 0x01)));
        require(arg1 == 0);
        require(arg1);
        require(((arg1 * 0x0de0b6b3a7640000) / arg1) == 0x0de0b6b3a7640000);
        require(!bytes1(_coldStorage / 0x010000));
        require(!bytes1(_coldStorage / 0x01000000));
        (bool success, bytes memory ret0) = address(_devFeesAddr / 0x01).transfer(store_k);
        store_k = 0;
        require(!(arg1 * 0x0de0b6b3a7640000) > (address(this).balance));
        (bool success, bytes memory ret0) = address(arg0).transfer(arg1 * 0x0de0b6b3a7640000);
        require(arg1 == 0);
    }
    
    /// @custom:selector    0x0da590d4
    /// @custom:signature   withdrawDevFees() public
    function withdrawDevFees() public {
        require(bytes1(_coldStorage / 0x01000000));
        (bool success, bytes memory ret0) = address(_devFeesAddr / 0x01).transfer(store_k);
        store_k = 0;
    }
    
    /// @custom:selector    0x9ea55bb0
    /// @custom:signature   updateFeeAmount(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function updateFeeAmount(uint256 arg0) public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        require(arg0 < 0);
        require(!arg0 < 0);
        store_l = arg0 * 0x64;
    }
    
    /// @custom:selector    0xe77b077f
    /// @custom:signature   canExchange(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function canExchange(address arg0) public view returns (bool) {
        address var_a = address(arg0);
        return !(!bytes1(storage_map_n[var_a] / 0x01));
    }
    
    /// @custom:selector    0x4e2133ba
    /// @custom:signature   addExchangePartnerAddressAndRate(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function addExchangePartnerAddressAndRate(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        require(address(arg0).code.length > 0);
        address var_a = address(arg0);
        storage_map_n[var_a] = arg1;
    }
    
    /// @custom:selector    0x2aeacd4a
    /// @custom:signature   exchangeTokensFromOtherContract(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function exchangeTokensFromOtherContract(address arg0, address arg1, uint256 arg2) public {
        address var_a = address(msg.sender);
        require(storage_map_n[var_a] > 0);
        var_a = address(arg0);
        require(arg2 == 0);
        require(arg2);
        require(((arg2 * storage_map_n[var_a]) / arg2) == storage_map_n[var_a]);
        require(!(arg2 * storage_map_n[var_a]) > totalSupply);
        var_a = address(arg1);
        require(!(storage_map_n[var_a] + (arg2 * storage_map_n[var_a])) < storage_map_n[var_a]);
        var_a = address(arg1);
        storage_map_n[var_a] = storage_map_n[var_a] + (arg2 * storage_map_n[var_a]);
        require(!(arg2 * storage_map_n[var_a]) > totalSupply);
    }
    
    /// @custom:selector    0xc1d6036b
    /// @custom:signature   contractExchangeRate(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function contractExchangeRate(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_n[var_a];
    }
    
    /// @custom:selector    0x27e235e3
    /// @custom:signature   balances(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balances(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_b[var_b];
    }
    
    /// @custom:selector    0x88a8c95c
    /// @custom:signature   changeDev(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeDev(address arg0) public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        _owner = (address(arg0) * 0x01) | (uint96(_owner));
    }
    
    /// @custom:selector    0xec2f5685
    /// @custom:signature   exchangePartners(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function exchangePartners(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_b[var_b] / 0x01));
    }
    
    /// @custom:selector    0xafbddfa9
    /// @custom:signature   toggleFreezeTokensFlag() public
    function toggleFreezeTokensFlag() public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        if (_coldStorage / 0x01) {
            _coldStorage = (0 * 0x01) | (uint248(_coldStorage));
            _coldStorage = (0x01 * 0x01) | (uint248(_coldStorage));
        }
    }
    
    /// @custom:selector    0xc42edd61
    /// @custom:signature   payFeesToggle() public
    function payFeesToggle() public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        if (!_coldStorage / 0x01000000) {
            _coldStorage = (0 * 0x01000000) | (uint248(_coldStorage));
            _coldStorage = (0x01 * 0x01000000) | (uint248(_coldStorage));
        }
    }
    
    /// @custom:selector    0x53e1509c
    /// @custom:signature   addExchangePartnerTargetAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function addExchangePartnerTargetAddress(address arg0) public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        address var_a = address(arg0);
        storage_map_n[var_a] = (0x01 * 0x01) | (uint248(storage_map_n[var_a]));
    }
    
    /// @custom:selector    0xf4ed216c
    /// @custom:signature   removeExchangePartnerTargetAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function removeExchangePartnerTargetAddress(address arg0) public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        address var_a = address(arg0);
        storage_map_n[var_a] = (0 * 0x01) | (uint248(storage_map_n[var_a]));
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(address(msg.sender) == (address(_owner / 0x01)));
        _dev = (address(arg0) * 0x01) | (uint96(_dev));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public {
        address var_a = address(msg.sender);
        require(!storage_map_n[var_a] < arg1);
        require(!(address(arg0)) == (address(this)));
        require(address(arg0).code.length == 0);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_n[var_a]);
        var_a = address(msg.sender);
        storage_map_n[var_a] = storage_map_n[var_a] - arg1;
        var_a = address(arg0);
        require(!(storage_map_n[var_a] + arg1) < storage_map_n[var_a]);
        var_a = address(arg0);
        storage_map_n[var_a] = storage_map_n[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        var_a = address(arg0);
        require(bytes1(storage_map_n[var_a] / 0x01));
        address var_d = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_2aeacd4a(var_d); // call
        require(0x01);
        require(!bytes1(_coldStorage / 0x01));
        require(!(_frozenTokens + arg1) < _frozenTokens);
        _frozenTokens = _frozenTokens + arg1;
        var_a = address(msg.sender);
        require(!arg1 > storage_map_n[var_a]);
    }
    
    /// @custom:selector    0x626ebe39
    /// @custom:signature   toggleReceiveEth() public
    function toggleReceiveEth() public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        if (_coldStorage / 0x0100) {
            _coldStorage = (0 * 0x0100) | (uint248(_coldStorage));
            _coldStorage = (0x01 * 0x0100) | (uint248(_coldStorage));
        }
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   getBalance() public view returns (uint256)
    function getBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_n[var_a];
    }
    
    /// @custom:selector    0xda9c87fa
    /// @custom:signature   changePayRate(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changePayRate(uint256 arg0) public {
        require(address(msg.sender) == (address(_owner / 0x01)));
        require(!(address(msg.sender)) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_dev / 0x01)));
        _tokePerEth = arg0;
    }
    
    /// @custom:selector    0x6230ebda
    /// @custom:signature   defrostFrozenTokens() public
    function defrostFrozenTokens() public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        require(address(msg.sender) == (address(_owner / 0x01)));
        require(!(totalSupply + _frozenTokens) < totalSupply);
        totalSupply = totalSupply + _frozenTokens;
        _frozenTokens = 0;
    }
    
    /// @custom:selector    0x0a9a70c0
    /// @custom:signature   changeDevFeesAddr(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeDevFeesAddr(address arg0) public {
        require(address(msg.sender) == (address(_dev / 0x01)));
        _devFeesAddr = (address(arg0) * 0x01) | (uint96(_devFeesAddr));
    }
}