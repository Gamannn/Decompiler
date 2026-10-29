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
    string public constant name = "FIREDATE";
    uint256 public constant decimals = 0;
    string public constant symbol = "LIPS";
    uint256 public constant tokenCreationCap = 88000000000000000000000000;
    
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public fundingEndBlock;
    address public tokenFundDeposit;
    uint256 public fundingStartBlock;
    uint256 public tokenCrowdsaleCap;
    uint256 public totalSupply;
    uint256 public crowdsaleSupply;
    uint256 public tokenExchangeRate;
    mapping(bytes32 => bytes32) storage_map_k;
    address public ethFundDeposit;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        if (arg1 > storage_map_a[var_a]) {
            if (arg1 > storage_map_a[var_a]) {
                return 0;
                var_a = msg.sender;
                storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                var_a = address(arg0);
                storage_map_a[var_a] = arg1 + storage_map_a[var_a];
                emit Transfer(msg.sender, address(arg0), arg1);
                return 0x01;
                if (!arg1 > 0) {
                    var_a = msg.sender;
                    storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                    var_a = address(arg0);
                    storage_map_a[var_a] = arg1 + storage_map_a[var_a];
                    emit Transfer(msg.sender, address(arg0), arg1);
                    return 0x01;
                    return 0;
                }
            }
        }
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        if (arg2 > storage_map_a[var_a]) {
            if (arg2 > storage_map_a[var_a]) {
                if (arg2 > storage_map_a[var_a]) {
                    return 0;
                    var_a = address(arg1);
                    storage_map_a[var_a] = arg2 + storage_map_a[var_a];
                    var_a = address(arg0);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    var_a = msg.sender;
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    emit Transfer(address(arg0), address(arg1), arg2);
                    return 0x01;
                    if (!arg2 > 0) {
                        var_a = address(arg1);
                        storage_map_a[var_a] = arg2 + storage_map_a[var_a];
                        var_a = address(arg0);
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        var_a = msg.sender;
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        emit Transfer(address(arg0), address(arg1), arg2);
                        return 0x01;
                        return 0;
                    }
                }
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
    
    /// @custom:selector    0xb4427263
    /// @custom:signature   createTokens() public
    function createTokens() public {
        require(!bytes1(tokenFundDeposit / 0x010000000000000000000000000000000000000000));
        require(!block.number < fundingStartBlock);
        require(block.number < fundingEndBlock);
        require(msg.value > 0);
        require(msg.value);
        require(((tokenExchangeRate * msg.value) / msg.value) == tokenExchangeRate);
        require(((tokenExchangeRate * msg.value) + crowdsaleSupply) < crowdsaleSupply);
        require(!((tokenExchangeRate * msg.value) + crowdsaleSupply) < (tokenExchangeRate * msg.value));
        crowdsaleSupply = (tokenExchangeRate * msg.value) + crowdsaleSupply;
        require(!tokenCrowdsaleCap < ((tokenExchangeRate * msg.value) + crowdsaleSupply));
    }
    
    /// @custom:selector    0x05261aea
    /// @custom:signature   finalize(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function finalize(uint256 arg0) public {
        require(!bytes1(tokenFundDeposit / 0x010000000000000000000000000000000000000000));
        tokenFundDeposit = 0x010000000000000000000000000000000000000000 | (uint248(tokenFundDeposit));
        require(arg0 < address(this).balance);
        (bool success, bytes memory ret0) = address(ethFundDeposit).transfer(arg0);
    }
    
    /// @custom:selector    0xb0557bf1
    /// @custom:signature   updateParams(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function updateParams(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        if (block.number < fundingStartBlock) {
            if (!tokenFundDeposit / 0x010000000000000000000000000000000000000000) {
                tokenExchangeRate = arg0;
                tokenCrowdsaleCap = arg1;
                fundingStartBlock = arg2;
                fundingEndBlock = arg3;
            }
        }
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_a[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x50312c9e
    /// @custom:signature   checkContractBalance() public view returns (uint256)
    function checkContractBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x54fd4d50
    /// @custom:signature   version() public view returns (bytes memory)
    function version() public view returns (bytes memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_j)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j)))) / 0x02) {
            if (0x1f < (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02)) {
                var_c = 0x03;
                if ((var_a + 0x20) + (store_j & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_j))) / 0x02) > (0x20 + (var_a + 0x20))) {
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
        return storage_map_a[var_a];
    }
}