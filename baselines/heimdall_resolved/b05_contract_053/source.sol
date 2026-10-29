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
    uint256 public c;
    uint256 public istokensent;
    mapping(bytes32 => bytes32) storage_map_a;
    uint256 public totalowners;
    mapping(bytes32 => bytes32) storage_map_i;
    uint256 public isethsent;
    bytes public GetWalletData;
    uint256 public votestosend;
    address public sendto;
    uint256 public depositype;
    uint256 public initiatereplacevote;
    uint256 public theFunction;
    uint256 public a;
    uint256 public b;
    uint256 public areownerscreated;
    address public tokensaddress;
    uint256 public sendwithhex;
    uint256 public amounttosend;
    uint256 public initiatesendtoevote;
    address public d;
    uint256 public votestoreplace;
    uint256 public e;
    address public oldownertoreplace;
    uint256 public f;
    uint256 public g;
    address public newownerinsteadofoldowner;
    
    
    /// @custom:selector    0x09b4c4c7
    /// @custom:signature   ownerbyvotetosend(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ownerbyvotetosend(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0x3aecd0e3
    /// @custom:signature   getTokenBalance(address arg0) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function getTokenBalance(address arg0) public returns (uint256) {
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xf8f8a912
    /// @custom:signature   GetBalance() public view returns (uint256)
    function GetBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x90890809
    /// @custom:signature   Deposit(address arg0, uint256 arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function Deposit(address arg0, uint256 arg1, uint256 arg2) public payable {
        require(!arg2 == 0x01);
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!ret0.length < 0x20);
        require(arg1 == msg.value);
    }
    
    /// @custom:selector    0x691594f0
    /// @custom:signature   initiateSendTransaction(address arg0, uint256 arg1, uint256 arg2, uint256 arg3, address arg4, uint256 arg5) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    /// @param              arg4 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    function initiateSendTransaction(address arg0, uint256 arg1, uint256 arg2, uint256 arg3, address arg4, uint256 arg5) public payable {
        address var_a = address(msg.sender);
        require(address(storage_map_i[var_a] / 0x01) == (address(msg.sender)));
        require(!totalowners == 0x05);
        require(!initiatereplacevote == 0);
        require(!initiatereplacevote == 0);
        require(initiatereplacevote == 0);
        require(!arg3 == 0x01);
        theFunction = arg1;
        sendwithhex = arg3;
        sendto = (address(arg0) * 0x01) | (uint96(sendto));
        amounttosend = arg2;
        tokensaddress = (address(arg4) * 0x01) | (uint96(tokensaddress));
        depositype = arg5;
        votestosend = 0x01;
        initiatesendtoevote = 0x01;
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0x01;
        sendto = (address(arg0) * 0x01) | (uint96(sendto));
        amounttosend = arg2;
        tokensaddress = (address(arg4) * 0x01) | (uint96(tokensaddress));
        depositype = arg5;
        votestosend = 0x01;
        initiatesendtoevote = 0x01;
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0x01;
        require(!totalowners == 0x05);
        require(!totalowners == 0x05);
        require(totalowners == 0x05);
    }
    
    /// @custom:selector    0xf702e4c4
    /// @custom:signature   ownerbyid(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function ownerbyid(uint256 arg0) public view returns (address) {
        uint256 var_b = arg0;
        return address(storage_map_a[var_b] / 0x01);
    }
    
    /// @custom:selector    0x8d947097
    /// @custom:signature   CreateOwners(address arg0, address arg1, address arg2, address arg3, address arg4) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg3 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg4 ["address", "uint160", "bytes20", "int160"]
    function CreateOwners(address arg0, address arg1, address arg2, address arg3, address arg4) public payable {
        require(areownerscreated == 0);
        areownerscreated = 0x01;
        totalowners = 0x05;
        address var_a = address(arg0);
        storage_map_i[var_a] = (address(arg0) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(arg1);
        storage_map_i[var_a] = (address(arg1) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(arg2);
        storage_map_i[var_a] = (address(arg2) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(arg3);
        storage_map_i[var_a] = (address(arg3) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(arg4);
        storage_map_i[var_a] = (address(arg4) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = 0x01;
        storage_map_i[var_a] = (address(arg0) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = 0x02;
        storage_map_i[var_a] = (address(arg1) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = 0x03;
        storage_map_i[var_a] = (address(arg2) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = 0x04;
        storage_map_i[var_a] = (address(arg3) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = 0x05;
        storage_map_i[var_a] = (address(arg4) * 0x01) | (uint96(storage_map_i[var_a]));
        GetWalletData = (address(this) * 0x01) | (uint96(GetWalletData));
    }
    
    /// @custom:selector    0x9666fe3c
    /// @custom:signature   setCallContractValues(uint256 arg0, uint256 arg1, uint256 arg2, address arg3, uint256 arg4, uint256 arg5, uint256 arg6) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg4 ["uint256", "bytes32", "int256"]
    /// @param              arg5 ["uint256", "bytes32", "int256"]
    /// @param              arg6 ["uint256", "bytes32", "int256"]
    function setCallContractValues(uint256 arg0, uint256 arg1, uint256 arg2, address arg3, uint256 arg4, uint256 arg5, uint256 arg6) public payable {
        address var_a = address(msg.sender);
        require(address(storage_map_i[var_a] / 0x01) == (address(msg.sender)));
        a = arg0;
        b = arg1;
        c = arg2;
        d = (address(arg3) * 0x01) | (uint96(d));
        e = arg4;
        f = arg5;
        g = arg6;
    }
    
    /// @custom:selector    0x57fd8a4a
    /// @custom:signature   VoteToReplaceOwner() public payable
    function VoteToReplaceOwner() public payable {
        address var_a = address(msg.sender);
        require(address(storage_map_i[var_a] / 0x01) == (address(msg.sender)));
        require(!initiatereplacevote == 0x01);
        require(!totalowners == 0x05);
        require(!totalowners == 0x05);
        require(!totalowners == 0x05);
        require(totalowners == 0x05);
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0x01;
        votestoreplace = votestoreplace + 0x01;
        require(!votestoreplace == 0x03);
        var_a = address(oldownertoreplace / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(oldownertoreplace / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(oldownertoreplace / 0x01);
        storage_map_i[var_a] = uint96(storage_map_i[var_a]);
        var_a = address(newownerinsteadofoldowner / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(newownerinsteadofoldowner / 0x01);
        storage_map_i[var_a] = 0;
        var_a = 0x01;
        require(!(address(storage_map_i[var_a] / 0x01)) == (address(oldownertoreplace / 0x01)));
        var_a = 0x02;
        require(!(address(storage_map_i[var_a] / 0x01)) == (address(oldownertoreplace / 0x01)));
        var_a = 0x03;
        require(!(address(storage_map_i[var_a] / 0x01)) == (address(oldownertoreplace / 0x01)));
        var_a = 0x04;
        require(!(address(storage_map_i[var_a] / 0x01)) == (address(oldownertoreplace / 0x01)));
        var_a = 0x05;
        require(!(address(storage_map_i[var_a] / 0x01)) == (address(oldownertoreplace / 0x01)));
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestoreplace = 0;
        initiatereplacevote = 0;
        var_a = 0x05;
        storage_map_i[var_a] = (address(newownerinsteadofoldowner / 0x01) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestoreplace = 0;
        initiatereplacevote = 0;
        var_a = 0x04;
        storage_map_i[var_a] = (address(newownerinsteadofoldowner / 0x01) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestoreplace = 0;
        initiatereplacevote = 0;
        var_a = 0x03;
        storage_map_i[var_a] = (address(newownerinsteadofoldowner / 0x01) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestoreplace = 0;
        initiatereplacevote = 0;
        var_a = 0x02;
        storage_map_i[var_a] = (address(newownerinsteadofoldowner / 0x01) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestoreplace = 0;
        initiatereplacevote = 0;
        var_a = 0x01;
        storage_map_i[var_a] = (address(newownerinsteadofoldowner / 0x01) * 0x01) | (uint96(storage_map_i[var_a]));
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestoreplace = 0;
        initiatereplacevote = 0;
        require(address(oldownertoreplace / 0x01) == (address(msg.sender)));
        require(address(oldownertoreplace / 0x01) == (address(msg.sender)));
        require(!(address(oldownertoreplace / 0x01)) == (address(msg.sender)));
        if (!initiatereplacevote == 0x01) {
        }
    }
    
    /// @custom:selector    0x13205ed0
    /// @custom:signature   ownerbyaddress(address arg0) public view returns (address)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ownerbyaddress(address arg0) public view returns (address) {
        address var_b = address(arg0);
        return address(storage_map_a[var_b] / 0x01);
    }
    
    /// @custom:selector    0x3abc607e
    /// @custom:signature   VoteToSend() public payable
    function VoteToSend() public payable {
        address var_a = address(msg.sender);
        require(address(storage_map_i[var_a] / 0x01) == (address(msg.sender)));
        require(!initiatereplacevote == 0);
        require(!initiatereplacevote == 0);
        require(!initiatereplacevote == 0);
        require(initiatereplacevote == 0);
        votestosend = votestosend + 0x01;
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0x01;
        require(!votestosend == 0x03);
        require(!sendwithhex == 0x01);
        (bool success, bytes memory ret0) = address(sendto / 0x01).transfer(amounttosend);
        require(!theFunction == 0x01);
        uint256 var_d = 0x24 + var_d;
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).transfer(0);
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x02);
        var_d = 0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x24 + var_d)))))));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).transfer(0);
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x03);
        var_d = 0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x24 + var_d))))));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x04);
        var_d = 0x24 + var_d;
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x05);
        var_d = 0x20 + (0x24 + var_d);
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x06);
        var_d = 0x20 + (0x24 + var_d);
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x07);
        var_d = 0x20 + (0x24 + var_d);
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x08);
        var_d = 0x20 + (0x24 + var_d);
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x09);
        var_d = 0x20 + (0x20 + (0x20 + (0x20 + (0x20 + (0x24 + var_d)))));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x0a);
        var_d = 0x20 + (0x20 + (0x20 + (0x20 + (0x24 + var_d))));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x0b);
        var_d = 0x20 + (0x20 + (0x24 + var_d));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x0c);
        var_d = 0x20 + (0x20 + (0x24 + var_d));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x0d);
        var_d = 0x20 + (0x20 + (0x24 + var_d));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x0e);
        var_d = 0x20 + (0x20 + (0x24 + var_d));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x0f);
        var_d = 0x20 + (0x24 + var_d);
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!theFunction == 0x10);
        var_d = 0x20 + (0x20 + (0x20 + (0x20 + (0x24 + var_d))));
        require(!bytes1(var_d.length));
        (bool success, bytes memory ret0) = address(sendto / 0x01).{ value: storage_map_i[var_a] ether }adfepixw(); // call
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!depositype == 0x01);
        (bool success, bytes memory ret0) = address(sendto / 0x01).transfer(amounttosend);
        isethsent = 0x01;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        address var_o = address(sendto / 0x01);
        require(address(tokensaddress / 0x01).code.length);
        (bool success, bytes memory ret0) = address(tokensaddress / 0x01).{ value: storage_map_i[var_a] ether }many_msg_babbage(var_o); // call
        require(!ret0.length < 0x20);
        istokensent = 0x01;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        var_a = address(storage_map_i[var_a] / 0x01);
        storage_map_i[var_a] = 0;
        votestosend = 0;
        initiatesendtoevote = 0;
        require(!initiatesendtoevote == 0x01);
        require(initiatesendtoevote == 0x01);
    }
    
    /// @custom:selector    0x02e93ee3
    /// @custom:signature   ownerbyvotetoreplace(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function ownerbyvotetoreplace(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_a[var_b];
    }
    
    /// @custom:selector    0xabc9890b
    /// @custom:signature   initiateReplaceOwner(address arg0, address arg1) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function initiateReplaceOwner(address arg0, address arg1) public payable {
        address var_a = address(msg.sender);
        require(address(storage_map_i[var_a] / 0x01) == (address(msg.sender)));
        require(address(arg1) == (address(msg.sender)));
        require(address(arg0) == (address(msg.sender)));
        require(!totalowners == 0x05);
        require(!totalowners == 0x05);
        require(totalowners == 0x05);
        newownerinsteadofoldowner = (address(arg0) * 0x01) | (uint96(newownerinsteadofoldowner));
        oldownertoreplace = (address(arg1) * 0x01) | (uint96(oldownertoreplace));
        initiatereplacevote = 0x01;
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0x01;
        votestoreplace = votestoreplace + 0x01;
        require(address(arg0) == (address(msg.sender)));
        require(address(arg0) == (address(msg.sender)));
        require(!(address(arg0)) == (address(msg.sender)));
        newownerinsteadofoldowner = (address(arg0) * 0x01) | (uint96(newownerinsteadofoldowner));
        oldownertoreplace = (address(arg1) * 0x01) | (uint96(oldownertoreplace));
        initiatereplacevote = 0x01;
        var_a = address(msg.sender);
        storage_map_i[var_a] = 0x01;
        votestoreplace = votestoreplace + 0x01;
    }
}