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
    string public constant name = "GLXCoin";
    uint256 public constant minTokenPurchaseAmount = 8000000000000000;
    uint256 public constant preSaleBlockNumber = 169457;
    uint256 public constant decimals = 18;
    uint256 public constant ethFundDeposit = 1362205343907450185401257394704721365167629884690;
    string public constant symbol = "GLXC";
    uint256 public constant tokenPreSaleRate = 875;
    uint256 public constant tokenCrowdsaleRate = 700;
    uint256 public constant tokenCreationPreSaleCap = 10000000000000000000000000;
    uint256 public constant tokenCreationCap = 50000000000000000000000000;
    
    mapping(bytes32 => bytes32) storage_map_a;
    address public owner;
    uint256 public fundingEndBlock;
    bool public emergencyFlag;
    uint256 public finalBlockNumber;
    string public version;
    uint256 public totalSupply;
    uint256 public fundingStartBlock;
    
    event Mint(address, uint256);
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        if (storage_map_a[var_a] < arg1) {
            if (storage_map_a[var_a] < arg1) {
                return 0;
                var_a = address(msg.sender);
                storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                var_a = address(arg0);
                storage_map_a[var_a] = storage_map_a[var_a] + arg1;
                emit Transfer(address(msg.sender), address(arg0), arg1);
                return 0x01;
                if (!arg1 > 0) {
                    var_a = address(msg.sender);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg1;
                    var_a = address(arg0);
                    storage_map_a[var_a] = storage_map_a[var_a] + arg1;
                    emit Transfer(address(msg.sender), address(arg0), arg1);
                    return 0x01;
                    return 0;
                }
            }
        }
    }
    
    /// @custom:selector    0xa4821719
    /// @custom:signature   buyToken() public view
    function buyToken() public view {
        require(!bytes1(emergencyFlag / 0x01));
        require(!block.number > fundingEndBlock);
        require(!msg.value < 0x1c6bf526340000);
        require((fundingStartBlock + 0x0295f1) < fundingStartBlock);
        require(!(fundingStartBlock + 0x0295f1) < fundingStartBlock);
        require(!block.number < (fundingStartBlock + 0x0295f1));
        require(!block.number < (fundingStartBlock + 0x0295f1));
        require(msg.value == 0);
        require(msg.value);
        require(((msg.value * 0x02bc) / msg.value) == 0x02bc);
        require(msg.value == 0);
        require(msg.value == 0);
        require(msg.value);
        require(msg.value == 0);
    }
    
    /// @custom:selector    0x82222674
    /// @custom:signature   changeEndBlock(uint256 arg0) public returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function changeEndBlock(uint256 arg0) public returns (uint256) {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(arg0 > fundingStartBlock);
        fundingEndBlock = arg0;
        return fundingEndBlock;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        if (storage_map_a[var_a] < arg2) {
            if (storage_map_a[var_a] < arg2) {
                if (storage_map_a[var_a] < arg2) {
                    return 0;
                    var_a = address(arg1);
                    storage_map_a[var_a] = storage_map_a[var_a] + arg2;
                    var_a = address(arg0);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    var_a = address(msg.sender);
                    storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                    emit Transfer(address(arg0), address(arg1), arg2);
                    return 0x01;
                    if (!arg2 > 0) {
                        var_a = address(arg1);
                        storage_map_a[var_a] = storage_map_a[var_a] + arg2;
                        var_a = address(arg0);
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        var_a = address(msg.sender);
                        storage_map_a[var_a] = storage_map_a[var_a] - arg2;
                        emit Transfer(address(arg0), address(arg1), arg2);
                        return 0x01;
                        return 0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x9890220b
    /// @custom:signature   drain() public
    function drain() public {
        require(address(msg.sender) == (address(owner / 0x01)));
        (bool success, bytes memory ret0) = address(0xee9b66740ecf1a3e583e61b66c5b8563882b5d12).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_a[var_a];
    }
    
    /// @custom:selector    0x40c10f19
    /// @custom:signature   mint(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function mint(address arg0, uint256 arg1) public returns (bool) {
        require(address(msg.sender) == (address(owner / 0x01)));
        require(!bytes1(emergencyFlag / 0x01));
        require((totalSupply + arg1) < totalSupply);
        require(!(totalSupply + arg1) < totalSupply);
        totalSupply = totalSupply + arg1;
        require(!totalSupply > 0x295be96e64066972000000);
        address var_a = address(arg0);
        storage_map_a[var_a] = storage_map_a[var_a] + arg1;
        emit Mint(address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_a[var_a];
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
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        if (address(arg0) == 0) {
            owner = (address(arg0) * 0x01) | (uint96(owner));
        }
    }
}