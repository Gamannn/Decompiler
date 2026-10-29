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
    mapping(bytes32 => bytes32) storage_map_c;
    address public owner;
    uint256 public totalSupplyForPresale;
    uint256 public remainPackage;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public accountBuyLimit;
    
    event Pause();
    event Unpause();
    event BuyPresale(address);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x8456cb59
    /// @custom:signature   pause() public
    function pause() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        owner = (0x01 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        emit Pause();
    }
    
    /// @custom:selector    0xe086e5ec
    /// @custom:signature   withdrawETH() public
    function withdrawETH() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x9fcdec61
    /// @custom:signature   buyPresale() public payable
    function buyPresale() public payable {
        require(!bytes1(owner / 0x010000000000000000000000000000000000000000));
        address var_a = address(msg.sender);
        require((storage_map_c[var_a] + 0x01) < accountBuyLimit);
        require(remainPackage > 0);
        require(0x01f4);
        require(!msg.value < (0x470de4df820000 + (((0x2710 - remainPackage) / 0x01f4) * 0x2386f26fc10000)));
        var_a = address(msg.sender);
        storage_map_c[var_a] = storage_map_c[var_a] + 0x01;
        remainPackage = remainPackage - 0x01;
        emit BuyPresale(address(msg.sender));
    }
    
    /// @custom:selector    0x3f4ba83a
    /// @custom:signature   unpause() public
    function unpause() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(bytes1(owner / 0x010000000000000000000000000000000000000000));
        owner = (0 * 0x010000000000000000000000000000000000000000) | (uint248(owner));
        emit Unpause();
    }
    
    /// @custom:selector    0xbaf16d5a
    /// @custom:signature   accountToBoughtNum(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function accountToBoughtNum(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!(address(arg0)) == 0);
        emit OwnershipTransferred(address(owner / 0x01), address(arg0));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
}