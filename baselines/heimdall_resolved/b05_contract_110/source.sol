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
    uint256 public airEndtime;
    uint256 public airAmount;
    uint256 public airBegintime;
    uint256 public totalSupply;
    address public icoHolder;
    bool public decimals;
    uint256 public icoEndtime;
    bytes32 store_a;
    uint256 public icoRatio;
    mapping(bytes32 => bytes32) storage_map_b;
    uint32 public airLimitCount;
    uint256 public icoBegintime;
    address public icoSender;
    string public symbol;
    mapping(bytes32 => bytes32) storage_map_d;
    
    event ICO(address, uint256, uint256);
    event Airdrop(address, uint32, uint256);
    event Approval(address, address, uint256);
    event Transfer(address, address, uint256);
    event Withdraw(address, address, uint256);
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   name() public view returns (string memory)
    function name() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                uint256 var_c = 0;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(address(arg0));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_d[var_a]);
        var_a = address(arg0);
        require((storage_map_d[var_a] + arg1) > storage_map_d[var_a]);
        var_a = address(msg.sender);
        storage_map_d[var_a] = storage_map_d[var_a] - arg1;
        storage_map_d[var_a] = arg1 + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (arg1 + storage_map_d[var_a])));
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = msg.sender;
        require(!arg2 > storage_map_d[var_a]);
        var_a = msg.sender;
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        require(address(arg1));
        var_a = address(arg0);
        require(!arg2 > storage_map_d[var_a]);
        var_a = address(arg1);
        require((storage_map_d[var_a] + arg2) > storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = storage_map_d[var_a] - arg2;
        storage_map_d[var_a] = arg2 + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (arg2 + storage_map_d[var_a])));
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x5d452201
    /// @custom:signature   ico() public payable
    function ico() public payable {
        require(block.timestamp < icoBegintime);
        require(!block.timestamp < icoBegintime);
        require(!((icoRatio * msg.value) * (0x0a ** (bytes1(decimals)))) / 0x0de0b6b3a7640000);
        address var_a = address(icoSender);
        require(!((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000) > storage_map_d[var_a]);
        require(address(msg.sender));
        var_a = address(icoSender);
        require(!((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000) > storage_map_d[var_a]);
        var_a = address(msg.sender);
        require(storage_map_d[var_a] + ((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000) > storage_map_d[var_a]);
        var_a = address(icoSender);
        storage_map_d[var_a] = storage_map_d[var_a] - ((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000);
        storage_map_d[var_a] = ((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000) + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000) + storage_map_d[var_a])));
        emit Transfer(address(icoSender), address(msg.sender), ((icoRatio * msg.value) * (0x0a ** (bytes1(decimals)))) / 0x0de0b6b3a7640000);
        emit ICO(msg.sender, msg.value, ((icoRatio * msg.value) * (0x0a ** (bytes1(decimals)))) / 0x0de0b6b3a7640000);
        require((icoRatio * msg.value) * (0x0a ** (bytes1(decimals))) / 0x0de0b6b3a7640000);
        require(!block.timestamp > icoEndtime);
    }
    
    /// @custom:selector    0xa3fe1ade
    /// @custom:signature   airCountOf(address arg0) public view returns (uint32)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function airCountOf(address arg0) public view returns (uint32) {
        address var_b = address(arg0);
        return uint32(storage_map_h[var_b]);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_h[var_b];
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public
    function withdraw() public {
        (bool success, bytes memory ret0) = address(icoHolder).transfer(address(this).balance);
        emit Withdraw(msg.sender, address(icoHolder), address(this).balance);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x3884d635
    /// @custom:signature   airdrop() public
    function airdrop() public {
        require(block.timestamp < airBegintime);
        require(!block.timestamp < airBegintime);
        require(!(uint32(airLimitCount / 0x010000000000000000000000000000000000000000)) > 0);
        address var_a = msg.sender;
        require(uint32(storage_map_d[var_a]) < (uint32(airLimitCount / 0x010000000000000000000000000000000000000000)));
        require(address(msg.sender));
        var_a = address(airLimitCount);
        require(!airAmount > storage_map_d[var_a]);
        var_a = address(msg.sender);
        require((storage_map_d[var_a] + airAmount) > storage_map_d[var_a]);
        var_a = address(airLimitCount);
        storage_map_d[var_a] = storage_map_d[var_a] - airAmount;
        storage_map_d[var_a] = airAmount + storage_map_d[var_a];
        require(storage_map_d[var_a] + storage_map_d[var_a] == (storage_map_d[var_a] + (airAmount + storage_map_d[var_a])));
        emit Transfer(address(airLimitCount), address(msg.sender), airAmount);
        var_a = msg.sender;
        storage_map_d[var_a] = (uint32(storage_map_d[var_a] + 0x01)) | (uint224(storage_map_d[var_a]));
        emit Airdrop(msg.sender, uint32((storage_map_d[var_a] + 0x01) | (uint224(storage_map_d[var_a]))), airAmount);
        require(!(uint32(airLimitCount / 0x010000000000000000000000000000000000000000)) > 0);
        require(!block.timestamp > airEndtime);
    }
}