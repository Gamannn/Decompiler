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
    address public owner1;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public tokensPerWei;
    uint256 public ownerHistoryCount;
    mapping(bytes32 => bytes32) storage_map_m;
    address public owner2;
    address public pendingOwner2;
    uint256 public totalTokensSold;
    address public token;
    bool public paused;
    uint256 public totalWeiReceived;
    uint256 public maxCapTokens;
    uint256 public balance2;
    mapping(bytes32 => bytes32) storage_map_o;
    uint256 public balance1;
    uint256 public minPaymentWei;
    mapping(bytes32 => bytes32) storage_map_k;
    address public pendingOwner1;
    
    event OwnerRemovedEvent(address);
    event ChangeTokenPriceEvent(uint256, uint256);
    event ChangeMaxCapTokensEvent(uint256, uint256);
    event OwnerAddedEvent(address);
    event ChangeTokenEvent(address, address);
    
    /// @custom:selector    0xe982d5a9
    /// @custom:signature   transferOwnership1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership1(address arg0) public {
        require(address(owner1) == (address(msg.sender)));
        pendingOwner1 = (address(arg0)) | (uint96(pendingOwner1));
    }
    
    /// @custom:selector    0xe2b375a9
    /// @custom:signature   transferOwnership2(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership2(address arg0) public {
        require(address(owner2) == (address(msg.sender)));
        pendingOwner2 = (address(arg0)) | (uint96(pendingOwner2));
    }
    
    /// @custom:selector    0x173825d9
    /// @custom:signature   removeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function removeOwner(address arg0) public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        address var_a = address(arg0);
        require(bytes1(storage_map_f[var_a]));
        var_a = address(arg0);
        storage_map_f[var_a] = uint248(storage_map_f[var_a]);
        emit OwnerRemovedEvent(address(arg0));
    }
    
    /// @custom:selector    0x133f1389
    /// @custom:signature   isSuperOwner(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function isSuperOwner(address arg0) public view returns (bool) {
        if (address(owner1) == (address(arg0))) {
            return !(!(address(owner2)) == (address(arg0)));
            return !(!(address(owner1)) == (address(arg0)));
        }
    }
    
    /// @custom:selector    0x046f7da2
    /// @custom:signature   resume() public
    function resume() public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        require(bytes1(paused));
        paused = uint248(paused);
    }
    
    /// @custom:selector    0x144fa6d7
    /// @custom:signature   setToken(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setToken(address arg0) public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        require(address(arg0));
        require(!(address(token)) == (address(arg0)));
        emit ChangeTokenEvent(address(token), address(arg0));
        token = (address(arg0)) | (uint96(token));
    }
    
    /// @custom:selector    0x45fd9e23
    /// @custom:signature   claimOwnership1() public
    function claimOwnership1() public {
        require(address(pendingOwner1) == (address(msg.sender)));
        owner1 = (address(pendingOwner1)) | (uint96(owner1));
        pendingOwner1 = uint96(pendingOwner1);
    }
    
    /// @custom:selector    0x7065cb48
    /// @custom:signature   addOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function addOwner(address arg0) public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        require(address(arg0));
        address var_a = address(arg0);
        require(!bytes1(storage_map_f[var_a]));
        var_a = address(arg0);
        storage_map_f[var_a] = 0x01 | (uint248(storage_map_f[var_a]));
        ownerHistoryCount = ownerHistoryCount + 0x01;
        require(!ownerHistoryCount > (ownerHistoryCount + 0x01));
        var_a = 0x05;
        storage_map_k[var_a] = (address(arg0)) | (uint96(storage_map_k[var_a]));
        emit OwnerAddedEvent(address(arg0));
        var_a = 0x05;
        require(!(keccak256(var_a) + ownerHistoryCount) > ((ownerHistoryCount + 0x01) + keccak256(var_a)));
        var_a = 0x05;
        storage_map_k[var_a] = (address(arg0)) | (uint96(storage_map_k[var_a]));
        emit OwnerAddedEvent(address(arg0));
    }
    
    /// @custom:selector    0x8433f614
    /// @custom:signature   setMaxCapTokens(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setMaxCapTokens(uint256 arg0) public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        require(arg0 > 0);
        emit ChangeMaxCapTokensEvent(maxCapTokens, arg0);
        maxCapTokens = arg0;
    }
    
    /// @custom:selector    0x2a55feec
    /// @custom:signature   isBuyer(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function isBuyer(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_m[var_b]));
    }
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   pause() public
    function pause() public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        paused = 0x01 | (uint248(paused));
    }
    
    /// @custom:selector    0x461fc090
    /// @custom:signature   ownerHistory(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ownerHistory(uint256 arg0) public view returns (address) {
        if (arg0 < ownerHistoryCount) {
            var_a = 0x05;
            return address(storage_map_o[var_a]);
        }
    }
    
    /// @custom:selector    0xa75343bf
    /// @custom:signature   claimOwnership2() public
    function claimOwnership2() public {
        require(address(pendingOwner2) == (address(msg.sender)));
        owner2 = (address(pendingOwner2)) | (uint96(owner2));
        pendingOwner2 = uint96(pendingOwner2);
    }
    
    /// @custom:selector    0x53aaef7d
    /// @custom:signature   weiToTokens(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function weiToTokens(uint256 arg0) public view returns (uint256) {
        if (!arg0) {
            if (arg0) {
                if (((tokensPerWei * arg0) / arg0) == tokensPerWei) {
                    return tokensPerWei * arg0;
                }
            }
        }
    }
    
    /// @custom:selector    0x4eea9a8d
    /// @custom:signature   withdraw2(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdraw2(address arg0) public {
        require(address(owner2) == (address(msg.sender)));
        require(!balance2 > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(balance2);
    }
    
    /// @custom:selector    0x2f54bf6e
    /// @custom:signature   isOwner(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function isOwner(address arg0) public view returns (bool) {
        if (address(owner1) == (address(arg0))) {
            if (address(owner2) == (address(arg0))) {
                address var_a = address(arg0);
                return !(!bytes1(storage_map_f[var_a]));
                return !(!(address(owner2)) == (address(arg0)));
            }
        }
    }
    
    /// @custom:selector    0x6a61e5fc
    /// @custom:signature   setTokenPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setTokenPrice(uint256 arg0) public {
        require(address(owner1) == (address(msg.sender)));
        require(address(owner2) == (address(msg.sender)));
        require(arg0 > 0);
        emit ChangeTokenPriceEvent(tokensPerWei, arg0);
        tokensPerWei = arg0;
    }
    
    /// @custom:selector    0xf569a2fc
    /// @custom:signature   withdraw1(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdraw1(address arg0) public {
        require(address(owner1) == (address(msg.sender)));
        require(!balance1 > 0);
        (bool success, bytes memory ret0) = address(arg0).transfer(balance1);
    }
    
    /// @custom:selector    0x760a81b6
    /// @custom:signature   ownerMap(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ownerMap(address arg0) public view returns (bool) {
        address var_b = address(arg0);
        return !(!bytes1(storage_map_m[var_b]));
    }
    
    /// @custom:selector    0xf5af4035
    /// @custom:signature   sellTokensForEth(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function sellTokensForEth(address arg0, uint256 arg1) public payable {
        require(!bytes1(paused));
        require(!arg1 < minPaymentWei);
        require(!arg1);
        require(arg1);
        require(((tokensPerWei * arg1) / arg1) == tokensPerWei);
        require(!((tokensPerWei * arg1) + totalTokensSold) < totalTokensSold);
        require(!((tokensPerWei * arg1) + totalTokensSold) > maxCapTokens);
        uint256 var_a = 0;
        address var_c = address(arg0);
        uint256 var_d = tokensPerWei * arg1;
        require(address(token).code.length);
        (bool success, bytes memory ret0) = address(token).{ gas: gasleft() - 0x02c6, value: var_a ether }Unresolved_6c197ff5(var_c, var_d); // call
        require(var_e.length);
    }
}