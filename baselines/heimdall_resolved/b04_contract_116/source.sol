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
    uint256 public constant MAX_AMOUNT_SCALE = 1000;
    uint256 public constant MIN_AMOUNT_SCALE = 1;
    
    uint256 public controllerNode;
    bool public holderLocked;
    bytes32 store_b;
    uint256 public licenceAmountScaled;
    address public ensRegistry;
    address public cryptoFloat;
    address public tokenHolder;
    address public tknContractAddress;
    
    event UpdatedLicenceAmount(uint256);
    event TransferredToTokenHolder(address, address, address, uint256);
    event TransferredToCryptoFloat(address, address, address, uint256);
    
    /// @custom:selector    0xd08b4ecc
    /// @custom:signature   lockFloat() public
    function lockFloat() public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x42719faa
    /// @custom:signature   updateHolder(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function updateHolder(address arg0) public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x0d42e82f
    /// @custom:signature   updateTKNContractAddress(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function updateTKNContractAddress(address arg0) public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x68ce74e7
    /// @custom:signature   updateLicenceAmount(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function updateLicenceAmount(uint256 arg0) public {
        require(msg.sender == (address(holderLocked)), "the sender isn't the DAO");
        require(!(!0x01 > arg0), "licence amount out of range");
        require(!(arg0 > 0x03e8), "licence amount out of range");
        licenceAmountScaled = arg0;
        emit UpdatedLicenceAmount(arg0);
        require(!(0x01 > arg0), "licence amount out of range");
        licenceAmountScaled = arg0;
        emit UpdatedLicenceAmount(arg0);
    }
    
    /// @custom:selector    0x1b3c96b4
    /// @custom:signature   load(address arg0, uint256 arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function load(address arg0, uint256 arg1) public payable {
        require(!(address(tknContractAddress) == (address(arg0))), "SafeMath: division by zero");
        require(arg1, "SafeMath: division by zero");
        require(arg1, "SafeMath: division by zero");
        require(((0x03e8 * arg1) / arg1) == 0x03e8, "SafeMath: division by zero");
        require((licenceAmountScaled + 0x03e8) > 0, "SafeMath: division by zero");
        require(licenceAmountScaled + 0x03e8, "SafeMath: subtraction overflow");
        require(!((0x03e8 * arg1) / (licenceAmountScaled + 0x03e8) > arg1), "SafeMath: subtraction overflow");
        require(!(address(arg0)), "SafeERC20: call to non-contract");
        uint256 var_a = 0x64 + (var_f - var_f);
        uint256 var_f = var_f + 0x84;
        require(!(!address(arg0).code.length), "SafeERC20: call to non-contract");
        require(var_f.length < 0x20, "SafeERC20: low-level call failed");
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }adfepixw(); // call
        require(ret0.length == 0, "SafeERC20: low-level call failed");
        require(!var_n, "SafeERC20: ERC20 operation did not succeed");
        require(!(var_n < 0x20), "SafeERC20: ERC20 operation did not succeed");
        require(var_a, "SafeERC20: ERC20 operation did not succeed");
        require(!(!address(arg0).code.length), "SafeERC20: call to non-contract");
        var_f = var_f + (uint248(ret0.length + 0x3f));
        require(!var_f.length, "SafeERC20: call to non-contract");
        var_f = var_f + 0x84;
        require(!(!address(arg0).code.length), "SafeERC20: call to non-contract");
        require(msg.value == arg1, "ETH sent is not equal to amount");
        (bool success, bytes memory ret0) = address(tokenHolder).transfer(arg1 - ((0x03e8 * arg1) / (licenceAmountScaled + 0x03e8)));
        (bool success, bytes memory ret0) = address(cryptoFloat).transfer((0x03e8 * arg1) / (licenceAmountScaled + 0x03e8));
        emit TransferredToTokenHolder(msg.sender, address(tokenHolder), address(arg0), arg1 - ((0x03e8 * arg1) / (licenceAmountScaled + 0x03e8)));
        emit TransferredToCryptoFloat(msg.sender, address(cryptoFloat), address(arg0), (0x03e8 * arg1) / (licenceAmountScaled + 0x03e8));
    }
    
    /// @custom:selector    0x0bf25c91
    /// @custom:signature   lockTKNContractAddress() public
    function lockTKNContractAddress() public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0xe3d80242
    /// @custom:signature   updateLicenceDAO(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function updateLicenceDAO(address arg0) public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0xd0cddd67
    /// @custom:signature   updateFloat(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function updateFloat(address arg0) public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x4ac22b3c
    /// @custom:signature   lockLicenceDAO() public
    function lockLicenceDAO() public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0xd1696b16
    /// @custom:signature   lockHolder() public
    function lockHolder() public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
    
    /// @custom:selector    0x996cba68
    /// @custom:signature   claim(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function claim(address arg0, address arg1, uint256 arg2) public {
        var_b = controllerNode;
        require(address(store_b).code.length);
        (bool success, bytes memory ret0) = address(store_b).Unresolved_0178b8bf(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = controllerNode;
        require(address(var_c.length).code.length);
        (bool success, bytes memory ret0) = address(var_c.length).Unresolved_3b3b57de(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(address(var_c.length).code.length);
    }
}