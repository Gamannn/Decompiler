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
    address public bank2;
    address public bank1;
    string public symbol;
    uint256 public earnedEthWei;
    uint256 public nextRoundReserve;
    bool public icoState;
    uint256 public totalSupply;
    bytes32 store_a;
    uint256 public bank2Val;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public soldShitWei;
    address public owner;
    uint256 public bank1Val;
    bool public decimals;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 public bankValReserve;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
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
        address var_a = msg.sender;
        if (!arg1 > storage_map_d[var_a]) {
            var_a = msg.sender;
            storage_map_d[var_a] = storage_map_d[var_a] - arg1;
            var_a = address(arg0);
            if (!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]) {
                var_a = address(arg0);
                storage_map_d[var_a] = arg1 + storage_map_d[var_a];
                emit Transfer(msg.sender, address(arg0), arg1);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x7362377b
    /// @custom:signature   withdrawEther() public
    function withdrawEther() public {
        require(msg.sender == (address(bank1)));
        require(msg.sender == (address(bank2)));
        require(!msg.sender == (address(bank1)));
        require(!msg.sender == (address(bank2)));
        (bool success, bytes memory ret0) = address(bank2).transfer(bank2Val);
        bank2Val = 0;
        (bool success, bytes memory ret0) = address(bank1).transfer(bank1Val);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = msg.sender;
        var_a = address(arg0);
        if (!arg2 > storage_map_d[var_a]) {
            var_a = address(arg0);
            storage_map_d[var_a] = storage_map_d[var_a] - arg2;
            var_a = address(arg1);
            if (!(arg2 + storage_map_d[var_a]) < storage_map_d[var_a]) {
                var_a = address(arg1);
                storage_map_d[var_a] = arg2 + storage_map_d[var_a];
                if (!arg2 > storage_map_d[var_a]) {
                    var_a = msg.sender;
                    storage_map_d[var_a] = storage_map_d[var_a] - arg2;
                    emit Transfer(address(arg0), address(arg1), arg2);
                    return 0x01;
                }
            }
        }
    }
    
    /// @custom:selector    0x66188463
    /// @custom:signature   decreaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function decreaseApproval(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!arg1 > storage_map_d[var_a]) {
            var_a = address(arg0);
            storage_map_d[var_a] = 0;
            var_a = address(arg0);
            emit Approval(msg.sender, address(arg0), storage_map_d[var_a]);
            return 0x01;
            if (!arg1 > storage_map_d[var_a]) {
                var_a = address(arg0);
                storage_map_d[var_a] = storage_map_d[var_a] - arg1;
                var_a = address(arg0);
                emit Approval(msg.sender, address(arg0), storage_map_d[var_a]);
                return 0x01;
            }
        }
    }
    
    /// @custom:selector    0x7b274afc
    /// @custom:signature   stopIco() public
    function stopIco() public {
        require(msg.sender == (address(owner)));
        icoState = 0x02 | (uint248(icoState));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_d[var_a];
    }
    
    /// @custom:selector    0x89311e6f
    /// @custom:signature   startIco() public
    function startIco() public {
        require(msg.sender == (address(owner)));
        icoState = 0x01 | (uint248(icoState));
    }
    
    /// @custom:selector    0xfaf5115f
    /// @custom:signature   setBank(address arg0, address arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function setBank(address arg0, address arg1) public {
        require(msg.sender == (address(owner)));
        require(!address(bank1));
        require(!address(bank2));
        require(address(arg0));
        require(address(arg1));
        bank1 = (address(arg0)) | (uint96(bank1));
        bank2 = (address(arg1)) | (uint96(bank2));
        address var_a = address(arg0 | (uint96(bank1)));
        storage_map_d[var_a] = 0x056d3e117255b78c0000;
        var_a = address(bank2);
        storage_map_d[var_a] = 0x056d3e117255b78c0000;
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        require(!arg1);
        var_a = address(arg0);
        require(!storage_map_d[var_a]);
        var_a = address(arg0);
        storage_map_d[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xd73dd623
    /// @custom:signature   increaseApproval(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function increaseApproval(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        if (!(arg1 + storage_map_d[var_a]) < storage_map_d[var_a]) {
            var_a = address(arg0);
            storage_map_d[var_a] = arg1 + storage_map_d[var_a];
            emit Approval(msg.sender, address(arg0), arg1 + storage_map_d[var_a]);
            return 0x01;
        }
    }
}