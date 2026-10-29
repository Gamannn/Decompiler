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
    uint256 public constant HARDCAP_TOKENS_ICO = 70000000000000000000000000;
    uint256 public constant MINCAP_TOKENS = 5000000000000000000000000;
    uint256 public constant RESERVED_TOKENS_BACE_TEAM = 20000000000000000000000000;
    uint256 public constant RESERVED_TOKENS_ANGLE = 10000000000000000000000000;
    uint256 public constant BACE_ETH = 1800;
    uint256 public constant PREICO_BONUS = 20;
    uint256 public constant HARDCAP_TOKENS_PRE_ICO = 10000000000000000000000000;
    
    uint256 public getPreIcoTokenHoldersAddressesCount;
    mapping(bytes32 => bytes32) storage_map_s;
    bool public isPreIcoStage;
    uint256 public preIcoTotalCollected;
    uint256 public getIcoTokenHoldersAddressesCount;
    uint256 public minInvestments;
    uint256 public preIcoSoldTokens;
    mapping(bytes32 => bytes32) storage_map_m;
    uint256 public icoStartTime;
    uint256 public guardInterval;
    bool public icoInstalled;
    address public whitelist;
    uint256 public getPreIcoInvestorsAddressesCount;
    uint256 public exchangeRatePreIco;
    address public token;
    mapping(bytes32 => bytes32) storage_map_a;
    address public owner;
    mapping(bytes32 => bytes32) storage_map_ab;
    uint256 public getIcoInvestorsAddressesCount;
    uint256 public hardCapIco;
    bytes32 store_o;
    uint256 public icoSoldTokens;
    bool public isPreIcoFinish;
    uint256 public exchangeRateIco;
    uint256 public icoTotalCollected;
    uint256 public minCap;
    bool public isIcoFailed;
    uint256 public hardCapPreIco;
    address public getWithdrawalWallet;
    uint256 public maxInvestments;
    
    event Pause();
    event OwnershipTransferred(address, address);
    event Unpause();
    
    /// @custom:selector    0xd758d944
    /// @custom:signature   icoTokenHolders(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function icoTokenHolders(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x57e71cd7
    /// @custom:signature   setPreIcoHardCap(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setPreIcoHardCap(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(bytes1(token));
        require(block.timestamp < isPreIcoFinish);
        require(!arg0 > hardCapIco);
        hardCapPreIco = arg0;
    }
    
    /// @custom:selector    0x590e1ae3
    /// @custom:signature   refund() public view
    function refund() public view {
        require(!bytes1(icoInstalled));
        require(!block.timestamp > isIcoFailed);
        require(!block.timestamp > isIcoFailed);
        require(block.timestamp > isIcoFailed);
        address var_a = address(msg.sender);
        require(!(storage_map_m[var_a] + storage_map_m[var_a]) < storage_map_m[var_a]);
        require(!(guardInterval + isIcoFailed) < isIcoFailed);
        require(!block.timestamp > (guardInterval + isIcoFailed));
        if (!(preIcoSoldTokens + icoSoldTokens) < icoSoldTokens) {
            if (!(preIcoSoldTokens + icoSoldTokens) < minCap) {
            }
            if (!icoInstalled) {
            }
        }
    }
    
    /// @custom:selector    0x940bb344
    /// @custom:signature   burnUnsoldTokens() public
    function burnUnsoldTokens() public {
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(icoInstalled));
        require(block.timestamp > isIcoFailed);
        require(address(token / 0x0100).code.length);
        (bool success, bytes memory ret0) = address(token / 0x0100).{ gas: gasleft() - 0x02c6, value: 0 ether }burnFromIco(); // call
        store_o = 0x01 | (uint248(store_o));
        require(bytes1(icoInstalled));
    }
    
    /// @custom:selector    0x3a0046a3
    /// @custom:signature   preIcoTokenHolders(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function preIcoTokenHolders(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x75796f76
    /// @custom:signature   setWithdrawalWallet(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setWithdrawalWallet(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(address(arg0));
        getWithdrawalWallet = (address(arg0)) | (uint96(getWithdrawalWallet));
    }
    
    /// @custom:selector    0x1ee7ccc7
    /// @custom:signature   preIcoInvestorsAddresses(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function preIcoInvestorsAddresses(uint256 arg0) public view returns (address) {
        if (arg0 < getPreIcoInvestorsAddressesCount) {
            var_a = 0x0d;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0x077d256a
    /// @custom:signature   icoInvestorsAddresses(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function icoInvestorsAddresses(uint256 arg0) public view returns (address) {
        if (arg0 < getIcoInvestorsAddressesCount) {
            var_a = 0x0f;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0x210a854b
    /// @custom:signature   preIcoTokenHoldersAddresses(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function preIcoTokenHoldersAddresses(uint256 arg0) public view returns (address) {
        if (arg0 < getPreIcoTokenHoldersAddressesCount) {
            var_a = 0x13;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0xb92ddee6
    /// @custom:signature   setStartTimeIco(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setStartTimeIco(uint256 arg0, uint256 arg1) public {
        require(address(owner) == (address(msg.sender)));
        require(arg0 < block.timestamp);
        require(!arg1 > arg0);
        require(arg0 > isPreIcoFinish);
        icoStartTime = arg0;
        isIcoFailed = arg1;
        icoInstalled = 0x01 | (uint248(icoInstalled));
    }
    
    /// @custom:selector    0x77c34ee7
    /// @custom:signature   tokensRemainingIco() public view returns (uint256)
    function tokensRemainingIco() public view returns (uint256) {
        if (!store_o) {
            return 0;
            if (!block.timestamp > isPreIcoFinish) {
                if (!hardCapPreIco > hardCapIco) {
                }
            }
        }
    }
    
    /// @custom:selector    0xab2a5772
    /// @custom:signature   setIcoHardCap(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setIcoHardCap(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(bytes1(token));
        require(block.timestamp < isPreIcoFinish);
        require(arg0 > hardCapPreIco);
        hardCapIco = arg0;
    }
    
    /// @custom:selector    0xfe2d8933
    /// @custom:signature   preIcoInvestors(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function preIcoInvestors(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x9904e174
    /// @custom:signature   sellTokens() public payable
    function sellTokens() public payable {
        uint256 var_a = 0;
        address var_c = address(msg.sender);
        require(address(whitelist / 0x01).code.length);
        (bool success, bytes memory ret0) = address(whitelist / 0x01).{ gas: gasleft() - 0x02c6, value: var_a ether }isWhitelisted(var_c); // call
        require(var_d.length);
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        require(!address(msg.sender));
        require(!msg.value < minInvestments);
        require(!block.timestamp > isPreIcoStage);
        require(!bytes1(icoInstalled));
        require(!block.timestamp > icoStartTime);
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > icoStartTime);
        require(!block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        require(!block.timestamp > icoStartTime);
        require(block.timestamp > icoStartTime);
        if (block.timestamp > isPreIcoStage) {
            address var_e = address(msg.sender);
            if (!(msg.value + storage_map_ab[var_e]) < storage_map_ab[var_e]) {
                if (!(msg.value + storage_map_ab[var_e]) > maxInvestments) {
                    require(!(msg.value + storage_map_ab[var_e]) < storage_map_ab[var_e]);
                    require(!(msg.value + storage_map_ab[var_e]) > maxInvestments);
                    require(!storage_map_ab[var_e] > maxInvestments);
                    require(!(maxInvestments - storage_map_ab[var_e]) > msg.value);
                    require(block.timestamp > isPreIcoStage);
                    require(msg.value);
                    require(msg.value);
                    require(((exchangeRateIco * msg.value) / msg.value) == exchangeRateIco);
                    require(block.timestamp > isPreIcoStage);
                }
                require(!bytes1(store_o));
                require(block.timestamp > isPreIcoStage);
                require(!hardCapPreIco > hardCapIco);
            }
        }
        require(msg.value);
        require(msg.value);
        require(!bytes1(store_o));
        require(0 > 0);
        if (!block.timestamp > isPreIcoFinish) {
            if (!hardCapPreIco > hardCapIco) {
                require(!block.timestamp > isPreIcoFinish);
                require(!hardCapPreIco > hardCapIco);
            }
            require(!block.timestamp > isPreIcoFinish);
            require(block.timestamp < isIcoFailed);
            require(!block.timestamp > isPreIcoStage);
            require(block.timestamp > isPreIcoStage);
            require(!block.timestamp < isIcoFailed);
            require(!bytes1(store_o));
            require(0 > 0);
            require(block.timestamp > isPreIcoStage);
        }
        if (!block.timestamp > isPreIcoFinish) {
        }
        require(block.timestamp > isPreIcoStage);
        if (!block.timestamp > isPreIcoFinish) {
            require(!block.timestamp > isPreIcoFinish);
        }
        require(block.timestamp > isPreIcoStage);
        require(!bytes1(icoInstalled));
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        require(!block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        if (!block.timestamp > isPreIcoFinish) {
            if (0 > 0) {
            }
            if (!icoInstalled) {
                if (!block.timestamp > icoStartTime) {
                    require(!block.timestamp > isPreIcoFinish);
                }
                require(!bytes1(icoInstalled));
            }
            require(!block.timestamp > icoStartTime);
            require(!bytes1(icoInstalled));
        }
        require(address(msg.sender));
    }
    
    /// @custom:selector    0xae3b748d
    /// @custom:signature   setMinCap(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMinCap(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(bytes1(token));
        require(block.timestamp < isPreIcoFinish);
        minCap = arg0;
    }
    
    /// @custom:selector    0xc8997121
    /// @custom:signature   forwardFunds(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function forwardFunds(uint256 arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(icoInstalled));
        require(!block.timestamp > isIcoFailed);
        require(block.timestamp > isIcoFailed);
        require(!bytes1(icoInstalled));
        require(!block.timestamp > isIcoFailed);
        require(!block.timestamp > isIcoFailed);
        require(block.timestamp > isIcoFailed);
        (bool success, bytes memory ret0) = address(getWithdrawalWallet).transfer(arg0);
        require(!(guardInterval + isIcoFailed) < isIcoFailed);
        require(!(preIcoSoldTokens + icoSoldTokens) < icoSoldTokens);
        require(!(preIcoSoldTokens + icoSoldTokens) < minCap);
        require((preIcoSoldTokens + icoSoldTokens) < minCap);
        if (!icoInstalled) {
        }
        if (!(preIcoSoldTokens + icoSoldTokens) < icoSoldTokens) {
            if (!icoInstalled) {
                if (icoInstalled) {
                }
            }
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(address(arg0));
        emit OwnershipTransferred(address(owner), address(arg0));
        owner = (address(arg0)) | (uint96(owner));
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   pause() public
    function pause() public {
        require(address(owner) == (address(msg.sender)));
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        owner = 0x010000000000000000000000000000000000000000 | (uint248(owner));
        emit Pause();
    }
    
    /// @custom:selector    0x0edfe7ec
    /// @custom:signature   setBackendWallet(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setBackendWallet(address arg0) public {
        require(address(owner) == (address(msg.sender)));
        require(address(arg0));
        icoInstalled = (uint96(icoInstalled)) | (0x0100 * (address(arg0)));
    }
    
    /// @custom:selector    0x9a956915
    /// @custom:signature   icoInvestors(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function icoInvestors(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x1dfa3ca8
    /// @custom:signature   thirdPartyInvestments(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function thirdPartyInvestments(address arg0, uint256 arg1) public {
        uint256 var_a = 0;
        address var_c = address(arg0);
        require(address(whitelist).code.length);
        (bool success, bytes memory ret0) = address(whitelist).{ gas: gasleft() - 0x02c6, value: var_a ether }isWhitelisted(var_c); // call
        require(var_d.length);
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        require(address(icoInstalled / 0x0100) == (address(msg.sender)));
        require(address(owner) == (address(msg.sender)));
        require(!address(arg0));
        require(arg1 > 0);
        require(!block.timestamp > isPreIcoStage);
        require(!bytes1(icoInstalled));
        require(!block.timestamp > icoStartTime);
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > icoStartTime);
        require(!block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        require(!block.timestamp > icoStartTime);
        require(block.timestamp > icoStartTime);
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        address var_e = address(arg0);
        require(!(arg1 + storage_map_ab[var_e]) < storage_map_ab[var_e]);
        require(maxInvestments);
        require(maxInvestments);
        require(((exchangeRateIco * maxInvestments) / maxInvestments) == exchangeRateIco);
        require(!(exchangeRateIco * maxInvestments) < (arg1 + storage_map_ab[var_e]));
        require(block.timestamp > isPreIcoStage);
        var_e = address(arg0);
        require(!(arg1 + storage_map_ab[var_e]) < storage_map_ab[var_e]);
        require(!bytes1(store_o));
        require(0 > 0);
        if (!block.timestamp > isPreIcoFinish) {
            if (!hardCapPreIco > hardCapIco) {
                if (!block.timestamp > isPreIcoFinish) {
                    if (0 > 0) {
                    }
                    require(!block.timestamp > isPreIcoFinish);
                    require(!hardCapPreIco > hardCapIco);
                    require(!block.timestamp > isPreIcoFinish);
                    require(block.timestamp < isIcoFailed);
                    require(!block.timestamp > isPreIcoStage);
                    require(!block.timestamp < isIcoFailed);
                    require(!bytes1(store_o));
                    require(0 > 0);
                    require(block.timestamp > isPreIcoStage);
                }
                require(block.timestamp > isPreIcoStage);
            }
        }
        if (!block.timestamp > isPreIcoFinish) {
        }
        require(block.timestamp > isPreIcoStage);
        if (!block.timestamp > isPreIcoFinish) {
            require(!block.timestamp > isPreIcoFinish);
        }
        require(block.timestamp > isPreIcoStage);
        require(!bytes1(icoInstalled));
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        require(!block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        require(block.timestamp > isPreIcoStage);
        if (!block.timestamp > isPreIcoFinish) {
            if (0 > 0) {
            }
            if (!icoInstalled) {
                if (!block.timestamp > icoStartTime) {
                    require(!block.timestamp > isPreIcoFinish);
                }
                require(!bytes1(icoInstalled));
            }
            require(!block.timestamp > icoStartTime);
            require(!bytes1(icoInstalled));
        }
    }
    
    /// @custom:selector    0x7f4dd7a5
    /// @custom:signature   icoTokenHoldersAddresses(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function icoTokenHoldersAddresses(uint256 arg0) public view returns (address) {
        if (arg0 < getIcoTokenHoldersAddressesCount) {
            var_a = 0x15;
            return address(storage_map_s[var_a]);
        }
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   unpause() public
    function unpause() public {
        require(address(owner) == (address(msg.sender)));
        require(bytes1(owner / 0x010000000000000000000000000000000000000000));
        owner = uint248(owner);
        emit Unpause();
    }
}