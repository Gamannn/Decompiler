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
    uint256 public constant decimals = 18;
    
    uint256 public totalInvestor;
    string public name;
    bytes32 store_e;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public totalSupply;
    bytes32 store_i;
    address public owner;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public totalContractBalance;
    uint256 public totalDonation;
    mapping(bytes32 => bytes32) storage_map_j;
    uint256 public myEthBalanceOf;
    
    event Transfer(address, address, uint256);
    
    /// @custom:selector    0xbefc3e2b
    /// @custom:signature   getInvested() public view returns (uint256)
    function getInvested() public view returns (uint256) {
        address var_a = msg.sender;
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0xd86479df
    /// @custom:signature   investedETH(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function investedETH(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0x1097b9ee
    /// @custom:signature   Unresolved_1097b9ee(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_1097b9ee(uint256 arg0) public view returns (bool) {
        require(!arg0);
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(((bytes1(store_e / 0x0100) * myEthBalanceOf) / myEthBalanceOf) == (bytes1(store_e / 0x0100)));
        if (0x64) {
            if (myEthBalanceOf) {
                if (myEthBalanceOf) {
                    if (0x64) {
                        return (myEthBalanceOf - ((bytes1(store_e / 0x0100) * myEthBalanceOf) / 0x64)) - 0;
                        return (myEthBalanceOf - 0) - 0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x949e8acd
    /// @custom:signature   myTokens() public view returns (uint256)
    function myTokens() public view returns (uint256) {
        address var_a = address(msg.sender);
        return storage_map_b[var_a];
    }
    
    /// @custom:selector    0x10d0ffdd
    /// @custom:signature   calculateTokensReceived(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function calculateTokensReceived(uint256 arg0) public view {
        require(arg0);
        require(arg0);
        require(((bytes1(store_e / 0x010000) * arg0) / arg0) == (bytes1(store_e / 0x010000)));
        if (0x64) {
            if (arg0) {
                if (arg0) {
                    if (0x64) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xbce24669
    /// @custom:signature   removeGame(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function removeGame(address arg0) public {
        require(msg.sender == (address(owner / 0x0100)));
        address var_a = address(arg0);
        storage_map_b[var_a] = uint248(storage_map_b[var_a]);
    }
    
    /// @custom:selector    0xd72d04db
    /// @custom:signature   addGame(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function addGame(address arg0) public {
        require(msg.sender == (address(owner / 0x0100)));
        address var_a = address(arg0);
        storage_map_b[var_a] = 0x01 | (uint248(storage_map_b[var_a]));
    }
    
    /// @custom:selector    0x16ff1c76
    /// @custom:signature   appreciateTokenPrice() public view
    function appreciateTokenPrice() public view {
        address var_a = msg.sender;
        require(0x01 == (bytes1(storage_map_b[var_a])));
        require(!(msg.value + totalContractBalance) < totalContractBalance);
    }
    
    /// @custom:selector    0x7252bbf2
    /// @custom:signature   ethBalanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ethBalanceOf(address arg0) public view returns (uint256) {
        require(!0x01);
        address var_a = address(arg0);
        require(storage_map_b[var_a]);
        require(storage_map_b[var_a]);
        require(((myEthBalanceOf - 0) - 0) * storage_map_b[var_a] / storage_map_b[var_a] == ((myEthBalanceOf - 0) - 0));
        require(0x0de0b6b3a7640000);
        return (((myEthBalanceOf - 0) - 0) * storage_map_b[var_a]) / 0x0de0b6b3a7640000;
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(((bytes1(store_e / 0x0100) * myEthBalanceOf) / myEthBalanceOf) == (bytes1(store_e / 0x0100)));
        if (0x64) {
            if (myEthBalanceOf) {
                if (myEthBalanceOf) {
                    if (0x64) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6b2f4632
    /// @custom:signature   totalEthereumBalance() public view returns (uint256)
    function totalEthereumBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x2397e4d7
    /// @custom:signature   sellToken(uint256 arg0) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function sellToken(uint256 arg0) public view {
        require(0x01 == (bytes1(owner)));
        require(0x01 == (bytes1(owner)));
        address var_a = address(msg.sender);
        require(storage_map_b[var_a] > 0);
        var_a = msg.sender;
        require(!arg0 > storage_map_b[var_a]);
        require(arg0);
        require(arg0);
        require(((myEthBalanceOf * arg0) / arg0) == myEthBalanceOf);
        require(0x0de0b6b3a7640000);
        require(msg.sender == (address(owner / 0x0100)));
    }
    
    /// @custom:selector    0x52dde1c3
    /// @custom:signature   payWithToken(uint256 arg0, address arg1) public view
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function payWithToken(uint256 arg0, address arg1) public view {
        address var_a = msg.sender;
        require(0x01 == (bytes1(storage_map_b[var_a])));
        require(!arg0 > 0);
        require(!0);
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(((bytes1(store_e / 0x0100) * myEthBalanceOf) / myEthBalanceOf) == (bytes1(store_e / 0x0100)));
        require(0x64);
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(0x64);
        require(arg0 > 0);
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        require(0x01 == (bytes1(owner)));
        require(0x01 == (bytes1(owner)));
        address var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        require(!arg1 > 0);
        require(arg1);
        require(arg1);
        require(((0x01 * arg1) / arg1) == 0x01);
        require(0x64);
        var_a = address(msg.sender);
        require(!arg1 > storage_map_b[var_a]);
        var_a = address(msg.sender);
        storage_map_b[var_a] = storage_map_b[var_a] - arg1;
        var_a = address(arg0);
        require(!((arg1 - ((0x01 * arg1) / 0x64)) + storage_map_b[var_a]) < storage_map_b[var_a]);
        emit Transfer(address(msg.sender), address(arg0), arg1);
        return 0x01;
        require(msg.sender == (address(owner / 0x0100)));
    }
    
    /// @custom:selector    0xdc62da61
    /// @custom:signature   checkGameListed(address arg0) public view returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function checkGameListed(address arg0) public view returns (bool) {
        address var_a = address(arg0);
        return !(!bytes1(storage_map_b[var_a]));
    }
    
    /// @custom:selector    0xa4821719
    /// @custom:signature   buyToken() public payable
    function buyToken() public payable {
        require(0x01 == (bytes1(owner)));
        require(0x01 == (bytes1(owner)));
        require(bytes1(owner));
        require(!msg.value < 0x5af3107a4000);
        address var_a = msg.sender;
        require(storage_map_b[var_a]);
        var_a = msg.sender;
        require(!(msg.value + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = msg.value + storage_map_b[var_a];
        require(msg.value);
        require(msg.value);
        require(((bytes1(store_e / 0x010000) * msg.value) / msg.value) == (bytes1(store_e / 0x010000)));
        require(0x64);
        require(msg.value);
        require(msg.value);
        require(0x64);
        require((bytes1(store_e / 0x010000) * msg.value) / 0x64);
        require((bytes1(store_e / 0x010000) * msg.value) / 0x64);
        require(bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / ((bytes1(store_e / 0x010000) * msg.value) / 0x64) == (bytes1(0x64 - (store_e))));
        require(0x64);
        require(bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64);
        require(bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64);
        require((0x0de0b6b3a7640000 * (bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64)) / (bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64) == 0x0de0b6b3a7640000);
        require(myEthBalanceOf);
        var_a = address(owner / 0x0100);
        require(!(((0x0de0b6b3a7640000 * (bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64)) / myEthBalanceOf) + storage_map_b[var_a]) < storage_map_b[var_a]);
        require(msg.sender == (address(owner / 0x0100)));
    }
    
    /// @custom:selector    0x87f5c846
    /// @custom:signature   ethBalanceOfNoFee(address arg0) public view
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ethBalanceOfNoFee(address arg0) public view {
        require(!0);
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(((bytes1(store_e / 0x0100) * myEthBalanceOf) / myEthBalanceOf) == (bytes1(store_e / 0x0100)));
        if (0x64) {
            if (myEthBalanceOf) {
                if (myEthBalanceOf) {
                    if (0x64) {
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
    
    /// @custom:selector    0xd784601a
    /// @custom:signature   myEthBalanceOfNoFee() public view
    function myEthBalanceOfNoFee() public view {
        require(!0);
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(((bytes1(store_e / 0x0100) * myEthBalanceOf) / myEthBalanceOf) == (bytes1(store_e / 0x0100)));
        if (0x64) {
            if (myEthBalanceOf) {
                if (myEthBalanceOf) {
                    if (0x64) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   symbol() public view returns (string memory)
    function symbol() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_i)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_i)))) / 0x02) {
            if (0x1f < (store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_i))) / 0x02)) {
                var_c = 0x02;
                if ((var_a + 0x20) + (store_i & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_i))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xc9a7623a
    /// @custom:signature   Unresolved_c9a7623a(uint256 arg0) public view returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_c9a7623a(uint256 arg0) public view returns (bool) {
        require(!arg0);
        require(myEthBalanceOf);
        require(myEthBalanceOf);
        require(((bytes1(store_e) * myEthBalanceOf) / myEthBalanceOf) == (bytes1(store_e)));
        if (0x64) {
            if (myEthBalanceOf) {
                if (myEthBalanceOf) {
                    if (0x64) {
                        return (((bytes1(store_e) * myEthBalanceOf) / 0x64) + myEthBalanceOf) + 0;
                        return (0 + myEthBalanceOf) + 0;
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xbde42d0e
    /// @custom:signature   buyTokenFromGame(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function buyTokenFromGame(address arg0) public payable {
        address var_a = msg.sender;
        require(0x01 == (bytes1(storage_map_b[var_a])));
        require(!msg.value < 0x5af3107a4000);
        var_a = msg.sender;
        require(storage_map_b[var_a]);
        var_a = msg.sender;
        require(!(msg.value + storage_map_b[var_a]) < storage_map_b[var_a]);
        var_a = msg.sender;
        storage_map_b[var_a] = msg.value + storage_map_b[var_a];
        require(msg.value);
        require(msg.value);
        require(((bytes1(store_e / 0x010000) * msg.value) / msg.value) == (bytes1(store_e / 0x010000)));
        require(0x64);
        require(msg.value);
        require(msg.value);
        require(0x64);
        require((bytes1(store_e / 0x010000) * msg.value) / 0x64);
        require((bytes1(store_e / 0x010000) * msg.value) / 0x64);
        require(bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / ((bytes1(store_e / 0x010000) * msg.value) / 0x64) == (bytes1(0x64 - (store_e))));
        require(0x64);
        require(bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64);
        require(bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64);
        require((0x0de0b6b3a7640000 * (bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64)) / (bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64) == 0x0de0b6b3a7640000);
        require(myEthBalanceOf);
        var_a = address(owner / 0x0100);
        require(!(((0x0de0b6b3a7640000 * (bytes1(0x64 - (store_e)) * ((bytes1(store_e / 0x010000) * msg.value) / 0x64) / 0x64)) / myEthBalanceOf) + storage_map_b[var_a]) < storage_map_b[var_a]);
    }
}