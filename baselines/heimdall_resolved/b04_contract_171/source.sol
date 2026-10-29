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
    uint256 public numberOfWhitelistedKitties;
    address public kittyCoreAddress;
    uint256 public globalAuctionDuration;
    uint256 public globalEndingSiringPrice;
    mapping(bytes32 => bytes32) storage_map_c;
    address public kittySiresAddress;
    uint256 public auctionCreationReward;
    
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x0292de45
    /// @custom:signature   ownerWithdrawKitty(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function ownerWithdrawKitty(address arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        address var_b = address(arg0);
        require(address(kittyCoreAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(kittyCoreAddress / 0x01).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
    }
    
    /// @custom:selector    0x40cbe83d
    /// @custom:signature   startingSiringPriceForKitty(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function startingSiringPriceForKitty(uint256 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x7b2868d2
    /// @custom:signature   ownerWithdrawAllEarnings() public
    function ownerWithdrawAllEarnings() public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        require(!auctionCreationReward == 0);
        require(auctionCreationReward);
        require(((auctionCreationReward * numberOfWhitelistedKitties) / auctionCreationReward) == numberOfWhitelistedKitties);
        require(!address(this).balance > (auctionCreationReward * numberOfWhitelistedKitties));
        require(!(auctionCreationReward * numberOfWhitelistedKitties) > address(this).balance);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance - (auctionCreationReward * numberOfWhitelistedKitties));
    }
    
    /// @custom:selector    0xfecb072d
    /// @custom:signature   kittyIsWhitelisted(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function kittyIsWhitelisted(uint256 arg0) public view returns (bool) {
        uint256 var_b = arg0;
        return !(!bytes1(storage_map_c[var_b] / 0x01));
    }
    
    /// @custom:selector    0x93f10108
    /// @custom:signature   ownerChangeGlobalEndingSiringPrice(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ownerChangeGlobalEndingSiringPrice(uint256 arg0) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        globalEndingSiringPrice = arg0;
    }
    
    /// @custom:selector    0xd5563f31
    /// @custom:signature   createAuction(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function createAuction(uint256 arg0) public {
        uint256 var_a = arg0;
        require((bytes1(storage_map_h[var_a] / 0x01)) == 0x01);
        var_a = arg0;
        uint256 var_d = arg0;
        require(address(kittyCoreAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(kittyCoreAddress / 0x01).{ value: 0 ether }Unresolved_4ad8c938(var_d); // call
        require(address(this).balance < auctionCreationReward);
        (bool success, bytes memory ret0) = address(msg.sender).transfer(auctionCreationReward);
    }
    
    /// @custom:selector    0xed393338
    /// @custom:signature   Unresolved_ed393338(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function Unresolved_ed393338(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        uint256 var_a = arg0;
        require(!(bytes1(storage_map_h[var_a] / 0x01)) == arg1);
        var_a = arg0;
        storage_map_h[var_a] = (arg1 * 0x01) | (uint248(storage_map_h[var_a]));
        require(!arg1);
        require(!(numberOfWhitelistedKitties + 0x01) < numberOfWhitelistedKitties);
        numberOfWhitelistedKitties = numberOfWhitelistedKitties + 0x01;
        require(!0x01 > numberOfWhitelistedKitties);
        numberOfWhitelistedKitties = numberOfWhitelistedKitties - 0x01;
    }
    
    /// @custom:selector    0x715018a6
    /// @custom:signature   renounceOwnership() public
    function renounceOwnership() public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        uint256 var_b = 0;
        emit OwnershipTransferred(address(isOwner / 0x01), 0);
        isOwner = var_b | (uint96(isOwner));
    }
    
    /// @custom:selector    0x4994f196
    /// @custom:signature   ownerChangeGlobalAuctionDuration(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ownerChangeGlobalAuctionDuration(uint256 arg0) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        globalAuctionDuration = arg0;
    }
    
    /// @custom:selector    0xf3086939
    /// @custom:signature   ownerCancelSiringAuction(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ownerCancelSiringAuction(uint256 arg0) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        uint256 var_b = arg0;
        require(address(kittySiresAddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(kittySiresAddress / 0x01).{ value: 0 ether }Unresolved_96b5a755(var_b); // call
    }
    
    /// @custom:selector    0xdb2e21bc
    /// @custom:signature   emergencyWithdraw() public
    function emergencyWithdraw() public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x7f0b27e5
    /// @custom:signature   ownerChangeAuctionCreationReward(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ownerChangeAuctionCreationReward(uint256 arg0) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        auctionCreationReward = arg0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        require(!(address(arg0)) == 0);
        emit OwnershipTransferred(address(isOwner / 0x01), address(arg0));
        isOwner = (address(arg0) * 0x01) | (uint96(isOwner));
    }
    
    /// @custom:selector    0xbba52e38
    /// @custom:signature   ownerChangeStartingSiringPrice(uint256 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function ownerChangeStartingSiringPrice(uint256 arg0, uint256 arg1) public {
        require(address(msg.sender) == (address(isOwner / 0x01)));
        uint256 var_a = arg0;
        storage_map_h[var_a] = arg1;
    }
}