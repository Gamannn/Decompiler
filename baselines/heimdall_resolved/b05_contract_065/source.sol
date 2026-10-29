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
    bytes32 store_u;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public aCap;
    uint256 public sChunk;
    bytes public viewSale;
    uint256 public sPrice;
    bytes32 store_j;
    mapping(bytes32 => bytes32) storage_map_g;
    uint256 public totalSupply;
    bytes32 store_a;
    uint256 public aTot;
    mapping(bytes32 => bytes32) storage_map_b;
    uint256 public aAmt;
    uint256 public aEBlock;
    address public owner;
    uint256 public sEBlock;
    uint256 public sCap;
    uint256 public sTot;
    address public newOwner;
    bool public decimals;
    uint256 public aSBlock;
    
    event Transfer(address, address, uint256);
    event Approval(address, address, uint256);
    event OwnershipTransferred(address, address);
    
    /// @custom:selector    0x06fdde03
    /// @custom:signature   name() public view returns (string memory)
    function name() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_a)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a)))) / 0x02) {
            if (0x1f < (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02)) {
                var_c = 0x03;
                if ((var_a + 0x20) + (store_a & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_a))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xcae9ca51
    /// @custom:signature   Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Unresolved_cae9ca51(address arg0, uint256 arg1, uint256 arg2) public returns (bool) {
        require(!arg2 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (((0x1f + (arg2)) / 0x20) * 0x20));
        var_e = address(arg0);
        storage_map_c[var_e] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        address var_g = msg.sender;
        require(!bytes1(var_a.length));
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_8f4ffcb1(var_g); // call
        return 0x01;
        require(address(arg0).code.length);
    }
    
    /// @custom:selector    0x069f5bdd
    /// @custom:signature   getAirdrop(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getAirdrop(address arg0) public {
        require(aSBlock > block.number);
        require(!aSBlock > block.number);
        require(aTot < aCap);
        require(aTot < aCap);
        aTot = 0x01 + aTot;
        require(address(arg0) == msg.sender);
        address var_a = address(arg0);
        require(!storage_map_g[var_a]);
        require(!address(arg0));
        require(0x02);
        var_a = address(this);
        require(!(aAmt / 0x02) > storage_map_g[var_a]);
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] - (aAmt / 0x02);
        var_a = address(arg0);
        require(!((aAmt / 0x02) + storage_map_g[var_a]) < storage_map_g[var_a]);
        require(!aCap);
        require(!block.number > aEBlock);
    }
    
    /// @custom:selector    0x23b872dd
    /// @custom:signature   transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function transferFrom(address arg0, address arg1, uint256 arg2) public returns (bool) {
        address var_a = address(arg0);
        require(!arg2 > storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        var_a = msg.sender;
        require(!arg2 > storage_map_g[var_a]);
        var_a = msg.sender;
        storage_map_g[var_a] = storage_map_g[var_a] - arg2;
        var_a = address(arg1);
        require(!(arg2 + storage_map_g[var_a]) < storage_map_g[var_a]);
        var_a = address(arg1);
        storage_map_g[var_a] = arg2 + storage_map_g[var_a];
        emit Transfer(address(arg0), address(arg1), arg2);
        return 0x01;
    }
    
    /// @custom:selector    0x76f25a84
    /// @custom:signature   startAirdrop(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function startAirdrop(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3) public {
        require(msg.sender == (address(owner)));
        aSBlock = arg0;
        aEBlock = arg1;
        aAmt = arg2;
        aCap = arg3;
        aTot = 0;
    }
    
    /// @custom:selector    0x1dc4f9ea
    /// @custom:signature   startSale(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    function startSale(uint256 arg0, uint256 arg1, uint256 arg2, uint256 arg3, uint256 arg4) public {
        require(msg.sender == (address(owner)));
        viewSale = arg0;
        sEBlock = arg1;
        sChunk = arg2;
        sPrice = arg3;
        sCap = arg4;
        sTot = 0;
    }
    
    /// @custom:selector    0x79ba5097
    /// @custom:signature   acceptOwnership() public
    function acceptOwnership() public {
        require(msg.sender == (address(newOwner)));
        emit OwnershipTransferred(address(owner), address(newOwner));
        owner = (address(newOwner)) | (uint96(owner));
        newOwner = uint96(newOwner);
    }
    
    /// @custom:selector    0x095ea7b3
    /// @custom:signature   approve(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function approve(address arg0, uint256 arg1) public returns (bool) {
        var_a = address(arg0);
        storage_map_g[var_a] = arg1;
        emit Approval(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        newOwner = (address(arg0)) | (uint96(newOwner));
    }
    
    /// @custom:selector    0xa9059cbb
    /// @custom:signature   transfer(address arg0, uint256 arg1) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function transfer(address arg0, uint256 arg1) public returns (bool) {
        address var_a = msg.sender;
        require(!arg1 > storage_map_g[var_a]);
        var_a = msg.sender;
        storage_map_g[var_a] = storage_map_g[var_a] - arg1;
        var_a = address(arg0);
        require(!(arg1 + storage_map_g[var_a]) < storage_map_g[var_a]);
        var_a = address(arg0);
        storage_map_g[var_a] = arg1 + storage_map_g[var_a];
        emit Transfer(msg.sender, address(arg0), arg1);
        return 0x01;
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   balanceOf(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function balanceOf(address arg0) public view returns (uint256) {
        address var_a = address(arg0);
        return storage_map_g[var_a];
    }
    
    /// @custom:selector    0x616eb638
    /// @custom:signature   clearETH() public
    function clearETH() public {
        require(msg.sender == (address(owner)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x95d89b41
    /// @custom:signature   symbol() public view returns (string memory)
    function symbol() public view returns (string memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_u)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_u)))) / 0x02) {
            if (0x1f < (store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_u))) / 0x02)) {
                var_c = 0x02;
                if ((var_a + 0x20) + (store_u & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_u))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x6643ef9f
    /// @custom:signature   tokenSale(address arg0) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function tokenSale(address arg0) public payable {
        require(viewSale > block.number);
        require(!viewSale > block.number);
        require(sTot < sCap);
        require(sTot < sCap);
        require(!sChunk);
        require(sPrice);
        sTot = 0x01 + sTot;
        require(address(arg0) == msg.sender);
        address var_a = address(arg0);
        require(!storage_map_g[var_a]);
        require(!address(arg0));
        var_a = address(this);
        require(!((sChunk * (msg.value / sPrice)) / 0x05) > storage_map_g[var_a]);
        var_a = address(this);
        storage_map_g[var_a] = storage_map_g[var_a] - ((sChunk * (msg.value / sPrice)) / 0x05);
        var_a = address(arg0);
        require(!(((sChunk * (msg.value / sPrice)) / 0x05) + storage_map_g[var_a]) < storage_map_g[var_a]);
        if (sPrice) {
            sTot = 0x01 + sTot;
            require(sPrice);
        }
        require(!sCap);
        require(!block.number > sEBlock);
    }
    
    /// @custom:selector    0xdd62ed3e
    /// @custom:signature   allowance(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function allowance(address arg0, address arg1) public view returns (uint256) {
        var_a = address(arg1);
        return storage_map_g[var_a];
    }
}