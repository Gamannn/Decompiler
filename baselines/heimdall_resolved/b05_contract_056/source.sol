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
    uint256 public endTime;
    string public symbol;
    uint256 public totalSupply;
    mapping(bytes32 => bytes32) storage_map_w;
    bytes32 store_o;
    address public owner;
    bytes32 store_p;
    bytes32 store_j;
    uint256 public tier;
    bytes32 store_v;
    string public name;
    uint256 public payRate;
    mapping(bytes32 => bytes32) storage_map_b;
    address public balanceMinusFeesOutstanding;
    uint256 public submitted;
    bytes32 store_g;
    uint256 store_q;
    bytes32 store_s;
    bytes32 store_r;
    address public foundation;
    address public dev;
    bool public decimals;
    bool public wait;
    
    event MiningStart(uint256, uint256, uint256);
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = address(msg.sender);
        require(!storage_map_b[var_a] < arg1);
        require(block.timestamp < endTime);
        require(!(address(arg0)) == (address(this)));
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] + arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(bytes1(wait / 0x01));
        require(!payRate == 0);
        require(0x0de0b6b3a7640000);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        totalSupply = totalSupply - arg1;
        emit Transfer(address(msg.sender), address(arg0), arg1);
        (bool success, bytes memory ret0) = address(msg.sender).transfer((arg1 * payRate) / 0x0de0b6b3a7640000);
        return 0x01;
        require(0x2710);
        store_g = balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710);
        require(0x0de0b6b3a7640000);
        payRate = (address(this).balance) - store_g;
        require(totalSupply / 0x0de0b6b3a7640000);
        if (wait / 0x01) {
            if (wait / 0x01) {
                if (!wait / 0x0100) {
                    wait = (0x01 * 0x01) | (uint248(wait));
                    wait = (0 * 0x0100) | (uint248(wait));
                    if (!wait / 0x010000) {
                    }
                    if (!wait / 0x010000) {
                        if (!tier == 0x05) {
                        }
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x1ef3755d
    /// @custom:signature   restart() public
    function restart() public {
        require(!bytes1(wait / 0x01));
        require(!block.timestamp < endTime);
        require(0x2710);
        balanceMinusFeesOutstanding = (address(this).balance * 0x07d0) / 0x2710;
        require(block.timestamp < endTime);
        require(0x2710);
        store_j = submitted;
        store_g = 0;
        balanceMinusFeesOutstanding = 0;
        require(!(balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) > 0);
        require(0x02);
        (bool success, bytes memory ret0) = address(foundation / 0x01).transfer((balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) / 0x02);
        require(0x04);
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer((balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) / 0x04);
        require(0x04);
        (bool success, bytes memory ret0) = address(dev / 0x01).transfer((balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) / 0x04);
        wait = (0 * 0x01) | (uint248(wait));
        wait = (0 * 0x0100) | (uint248(wait));
        wait = (0 * 0x010000) | (uint248(wait));
        endTime = block.timestamp + 0x069780;
        store_o = endTime + 0x015180;
        store_p = store_o + 0x015180;
        store_q = block.timestamp + 0x093a80;
        store_r = store_q + 0x069780;
        store_s = store_r + 0x015180;
        store_j = 0;
        submitted = 0;
        store_g = 0;
        payRate = 0;
        tier = 0;
        emit MiningStart(endTime, store_o, store_p);
        wait = (0 * 0x01) | (uint248(wait));
        wait = (0 * 0x0100) | (uint248(wait));
        wait = (0 * 0x010000) | (uint248(wait));
        endTime = block.timestamp + 0x069780;
        store_o = endTime + 0x015180;
        store_p = store_o + 0x015180;
        store_q = block.timestamp + 0x093a80;
        store_r = store_q + 0x069780;
        store_s = store_r + 0x015180;
        store_j = 0;
        submitted = 0;
        store_g = 0;
        payRate = 0;
        tier = 0;
        emit MiningStart(endTime, store_o, store_p);
        if (wait / 0x01) {
            if (wait / 0x01) {
                require(bytes1(wait / 0x01));
                wait = (0x01 * 0x01) | (uint248(wait));
                wait = (0 * 0x0100) | (uint248(wait));
                require(bytes1(wait / 0x01));
            }
            require(!bytes1(wait / 0x0100));
            require(!bytes1(wait / 0x010000));
        }
        require(bytes1(wait / 0x01));
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        var_a = address(msg.sender);
        var_a = address(arg0);
        require(storage_map_b[var_a] < arg2);
        require(!storage_map_b[var_a] < arg2);
        var_a = address(arg1);
        storage_map_b[var_a] = storage_map_b[var_a] + arg2;
        var_a = address(arg0);
        storage_map_b[var_a] = storage_map_b[var_a] - arg2;
        if (!storage_map_b[var_a] < 0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff) {
            emit Transfer(address(arg0), address(arg1), arg2);
            return 0x01;
            var_a = address(msg.sender);
            storage_map_b[var_a] = storage_map_b[var_a] - arg2;
            emit Transfer(address(arg0), address(arg1), arg2);
            return 0x01;
        }
    }
    
    /// @custom:selector    0x62779e15
    /// @custom:signature   payFees() public
    function payFees() public {
        require(block.timestamp < endTime);
        require(0x2710);
        store_j = submitted;
        store_g = 0;
        balanceMinusFeesOutstanding = 0;
        require(!(balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) > 0);
        require(0x02);
        (bool success, bytes memory ret0) = address(foundation / 0x01).transfer((balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) / 0x02);
        require(0x04);
        (bool success, bytes memory ret0) = address(owner / 0x01).transfer((balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) / 0x04);
        require(0x04);
        (bool success, bytes memory ret0) = address(dev / 0x01).transfer((balanceMinusFeesOutstanding + (((submitted - store_j) * 0x0212) / 0x2710)) / 0x04);
        if (wait / 0x01) {
            if (wait / 0x01) {
                if (!wait / 0x0100) {
                    wait = (0x01 * 0x01) | (uint248(wait));
                    wait = (0 * 0x0100) | (uint248(wait));
                    if (!wait / 0x010000) {
                    }
                    if (!wait / 0x010000) {
                        if (!tier == 0x05) {
                        }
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
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x65a5f1cd
    /// @custom:signature   changeFoundation(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeFoundation(address arg0) public {
        require(address(msg.sender) == (address(foundation / 0x01)));
        foundation = (address(arg0) * 0x01) | (uint96(foundation));
    }
    
    /// @custom:selector    0x88a8c95c
    /// @custom:signature   changeDev(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeDev(address arg0) public {
        require(address(msg.sender) == (address(dev / 0x01)));
        dev = (address(arg0) * 0x01) | (uint96(dev));
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_b[var_a] = arg1;
        emit Approval(address(msg.sender), address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf51fb6a1
    /// @custom:signature   leftInTier() public view returns (uint256)
    function leftInTier() public view returns (uint256) {
        if (!tier == 0x05) {
            return 0;
            if (tier < store_v) {
                var_b = 0x02;
                return (storage_map_w[var_b]) - submitted;
            }
        }
    }
    
    /// @custom:selector    0xa6f9dae1
    /// @custom:signature   changeOwner(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function changeOwner(address arg0) public {
        require(address(msg.sender) == (address(owner / 0x01)));
        owner = (address(arg0) * 0x01) | (uint96(owner));
    }
}