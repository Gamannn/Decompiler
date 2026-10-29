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
    address public cEth;
    mapping(bytes32 => bytes32) storage_map_g;
    address public cDai;
    address public adminOne;
    address public registry;
    address public adminTwo;
    address public usdcAddr;
    address public cUsdc;
    address public daiAddr;
    mapping(bytes32 => bytes32) storage_map_c;
    address public comptrollerAddr;
    mapping(bytes32 => bytes32) storage_map_m;
    address public ethAddr;
    
    event LogDepositToken(address, address, uint256);
    event LogWithdrawToken(address, address, uint256);
    event LogDepositCToken(address, uint256);
    event LogBorrowTknAndTransfer(address, address, uint256);
    event LogWithdrawCToken(address, uint256);
    event LogPayBorrowBack(address, address, uint256);
    event LogMintTknBack(address, address, uint256);
    event LogRedeemTknAndTransfer(address, address, uint256);
    
    /// @custom:selector    0x59999b41
    /// @custom:signature   collectTokens(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function collectTokens(address arg0) public {
        require(address(msg.sender) == (address(adminOne / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(adminTwo / 0x01)), "Not admin address");
        address var_f = address(arg0);
        require((bytes1(storage_map_c[var_f] / 0x01)) == 0);
        require(!(address(arg0)) == (address(ethAddr / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!(ret0.length < 0x20), "Transfer failed");
        require(var_c.length, "Transfer failed");
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x12320591
    /// @custom:signature   payBorrowBack(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function payBorrowBack(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).owner(); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(registry / 0x01).code.length);
        (bool success, bytes memory ret0) = address(registry / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_b = address(this);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_17bfdfbc(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = var_c.length;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_0e752702(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        emit LogPayBorrowBack(address(arg0), address(arg1), var_c.length);
        var_b = address(this);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }borrowBalanceCurrent(var_b); // call
        require(!ret0.length < 0x20);
        require(!(address(this).balance) == (address(this).balance));
        emit LogPayBorrowBack(address(arg0), address(arg1), var_c.length);
    }
    
    /// @custom:selector    0x74f28997
    /// @custom:signature   mintCollectedTkns(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function mintCollectedTkns(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender) == (address(adminOne / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(adminTwo / 0x01)), "Not admin address");
        require(!arg2 > 0);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length < arg2);
        var_b = var_c.length;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_a0712d68(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        emit LogMintTknBack(address(arg0), address(arg1), var_c.length);
        require(!(address(this).balance) < arg2);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: address(this).balance }mint(); // call
        require(!(address(this).balance) == (address(this).balance));
        emit LogMintTknBack(address(arg0), address(arg1), address(this).balance);
    }
    
    /// @custom:selector    0xede4edd0
    /// @custom:signature   exitMarket(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function exitMarket(address arg0) public {
        require(address(msg.sender) == (address(adminOne / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(adminTwo / 0x01)), "Not admin address");
        var_b = address(arg0);
        require(address(comptrollerAddr / 0x01).code.length);
        (bool success, bytes memory ret0) = address(comptrollerAddr / 0x01).{ value: 0 ether }Unresolved_ede4edd0(var_b); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x8f601f66
    /// @custom:signature   deposits(address arg0, address arg1) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function deposits(address arg0, address arg1) public view returns (uint256) {
        address var_b = address(arg0);
        var_b = address(arg1);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x0b066dbb
    /// @custom:signature   redeemTknAndTransfer(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function redeemTknAndTransfer(address arg0, address arg1, uint256 arg2) public {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).owner(); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(registry / 0x01).code.length);
        (bool success, bytes memory ret0) = address(registry / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_852a12e3(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        emit LogRedeemTknAndTransfer(address(arg0), address(arg1), arg2);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }redeemUnderlying(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        require(!(address(this).balance) == (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg2);
        emit LogRedeemTknAndTransfer(address(arg0), address(arg1), arg2);
    }
    
    /// @custom:selector    0xfb0f97a8
    /// @custom:signature   depositToken(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function depositToken(address arg0, address arg1, uint256 arg2) public payable {
        require(address(arg0) == (address(ethAddr / 0x01)));
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!(ret0.length < 0x20), "Not enough tkn to deposit");
        require(var_e.length, "Not enough tkn to deposit");
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_a0712d68(var_b); // call
        require(!ret0.length < 0x20);
        require(var_e.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_e.length == var_e.length);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }exchangeRateCurrent(); // call
        require(!(ret0.length < 0x20), "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!((0 + (var_e.length / 0x02)) < 0), "math-not-safe");
        require(var_e.length, "math-not-safe");
        require(var_e.length == 0, "math-not-safe");
        require(var_e.length == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!(0x06f05b59d3b20000 < 0), "math-not-safe");
        require(0x0de0b6b3a7640000, "math-not-safe");
        require(!(0 > arg2), "math-not-safe");
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + (((0 + (var_e.length / 0x02)) / var_e.length) - 0x01);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + (((0 + (var_e.length / 0x02)) / var_e.length) - 0x01);
        emit LogDepositToken(address(arg0), address(arg1), arg2);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + ((0 + (var_e.length / 0x02)) / var_e.length);
        var_f = address(arg1);
        storage_map_c[var_f] = storage_map_c[var_f] + ((0 + (var_e.length / 0x02)) / var_e.length);
        emit LogDepositToken(address(arg0), address(arg1), arg2);
        require(var_e.length, "math-not-safe");
        require(((((0 + (var_e.length / 0x02)) / var_e.length) * var_e.length) / var_e.length) == ((0 + (var_e.length / 0x02)) / var_e.length), "math-not-safe");
        require(0x02, "math-not-safe");
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: msg.value }mint(); // call
        require(!(address(this).balance) == (address(this).balance));
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }exchangeRateCurrent(); // call
        require(!ret0.length < 0x20);
    }
    
    /// @custom:selector    0x7cc4fc05
    /// @custom:signature   enterMarket(address[] arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function enterMarket(address[] arg0) public {
        require(!arg0 > 0x0100000000);
        uint256 var_a = var_a + (0x20 + (0x20 * (arg0)));
        require(address(msg.sender) == (address(adminOne / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(adminTwo / 0x01)), "Not admin address");
        var_e = (0x20 + (0x04 + var_a)) - (0x04 + var_a);
        require(!0 < (0x20 * var_a.length));
        require(address(comptrollerAddr / 0x01).code.length);
        (bool success, bytes memory ret0) = address(comptrollerAddr / 0x01).{ value: 0 ether }Unresolved_c2998238(var_e); // call
        var_a = var_a + (uint248(ret0.length + 0x1f));
        require(!ret0.length < 0x20);
        require(!var_a.length > 0x0100000000);
        require(!((var_a.length + var_a) + 0x20) > (var_a + ret0.length));
        require(!(var_h > 0x0100000000) | (((var_a.length + var_a) + 0x20) + (var_h * 0x20) > (var_a + ret0.length)));
    }
    
    /// @custom:selector    0x5811f0bf
    /// @custom:signature   setApproval(address arg0, uint256 arg1, address arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    function setApproval(address arg0, uint256 arg1, address arg2) public {
        require(address(msg.sender) == (address(adminOne / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(adminTwo / 0x01)), "Not admin address");
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_dd62ed3e(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!arg1 > var_c.length);
        var_b = address(arg2);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_095ea7b3(var_b); // call
    }
    
    /// @custom:selector    0x4aa9fc1a
    /// @custom:signature   borrowTknAndTransfer(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function borrowTknAndTransfer(address arg0, address arg1, uint256 arg2) public {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).owner(); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(registry / 0x01).code.length);
        (bool success, bytes memory ret0) = address(registry / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_c5ebeaec(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length);
        emit LogBorrowTknAndTransfer(address(arg0), address(arg1), arg2);
        var_b = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }borrow(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        require(!(address(this).balance) == (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(arg2);
        emit LogBorrowTknAndTransfer(address(arg0), address(arg1), arg2);
    }
    
    /// @custom:selector    0x558c3b2f
    /// @custom:signature   depositCTkn(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function depositCTkn(address arg0, uint256 arg1) public {
        address var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_23b872dd(var_b); // call
        require(!(ret0.length < 0x20), "Nothing to deposit");
        require(var_e.length, "Nothing to deposit");
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        var_f = address(arg0);
        storage_map_c[var_f] = storage_map_c[var_f] + arg1;
        emit LogDepositCToken(address(arg0), arg1);
    }
    
    /// @custom:selector    0x8e77b641
    /// @custom:signature   withdrawCTkn(address arg0, uint256 arg1) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function withdrawCTkn(address arg0, uint256 arg1) public {
        var_a = address(arg0);
        require(!storage_map_m[var_a] == 0);
        var_a = address(arg0);
        require(arg1 < storage_map_m[var_a]);
        address var_d = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_d); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - arg1;
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - arg1;
        emit LogWithdrawCToken(address(arg0), arg1);
        var_a = address(arg0);
        var_d = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }many_msg_babbage(var_d); // call
        require(!ret0.length < 0x20);
        require(var_f.length);
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - storage_map_m[var_a];
        var_a = address(arg0);
        storage_map_m[var_a] = storage_map_m[var_a] - storage_map_m[var_a];
        emit LogWithdrawCToken(address(arg0), storage_map_m[var_a]);
    }
    
    /// @custom:selector    0x05e9d9f2
    /// @custom:signature   mintTknBack(address arg0, address arg1, uint256 arg2) public payable
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function mintTknBack(address arg0, address arg1, uint256 arg2) public payable {
        require(address(msg.sender).code.length);
        (bool success, bytes memory ret0) = address(msg.sender).owner(); // staticcall
        require(!ret0.length < 0x20);
        uint256 var_b = address(var_c.length);
        require(address(registry / 0x01).code.length);
        (bool success, bytes memory ret0) = address(registry / 0x01).Unresolved_c4552791(var_b); // staticcall
        require(!(ret0.length < 0x20), "not-wallet-owner");
        require(!(address(var_c.length) == 0), "not-wallet-owner");
        require(address(var_c.length) == (address(msg.sender)), "not-wallet-owner");
        require(!arg2 > 0);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length < arg2);
        var_b = var_c.length;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_a0712d68(var_b); // call
        require(!ret0.length < 0x20);
        require(var_c.length == 0);
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!ret0.length < 0x20);
        require(!var_c.length == var_c.length);
        emit LogMintTknBack(address(arg0), address(arg1), var_c.length);
        require(!(address(this).balance) < arg2);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: address(this).balance }mint(); // call
        require(!(address(this).balance == (address(this).balance)), "not-user-wallet");
        emit LogMintTknBack(address(arg0), address(arg1), address(this).balance);
    }
    
    /// @custom:selector    0x0a165869
    /// @custom:signature   collectCTokens(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function collectCTokens(address arg0) public {
        require(address(msg.sender) == (address(adminOne / 0x01)), "Not admin address");
        require(address(msg.sender) == (address(adminTwo / 0x01)), "Not admin address");
        var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_b); // staticcall
        require(!(ret0.length < 0x20), "SafeMath: subtraction overflow");
        address var_f = address(arg0);
        require(!(storage_map_c[var_f] > var_c.length), "SafeMath: subtraction overflow");
        var_b = address(msg.sender);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!(ret0.length < 0x20), "CToken Transfer failed");
        require(var_c.length, "CToken Transfer failed");
    }
    
    /// @custom:selector    0xe9403256
    /// @custom:signature   totalDeposits(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function totalDeposits(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_g[var_b];
    }
    
    /// @custom:selector    0x01e33667
    /// @custom:signature   withdrawToken(address arg0, address arg1, uint256 arg2) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function withdrawToken(address arg0, address arg1, uint256 arg2) public {
        var_a = address(arg1);
        require(!storage_map_m[var_a] == 0);
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }exchangeRateCurrent(); // call
        require(!(ret0.length < 0x20), "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x0de0b6b3a7640000 == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!((0 + (var_d.length / 0x02)) < 0), "math-not-safe");
        require(var_d.length, "math-not-safe");
        var_a = address(arg1);
        require(!(((0 + (var_d.length / 0x02)) / var_d.length) > storage_map_m[var_a]), "math-not-safe");
        var_a = address(arg1);
        require(var_d.length == 0, "math-not-safe");
        require(var_d.length == 0, "math-not-safe");
        require(0x02, "math-not-safe");
        require(!(0x06f05b59d3b20000 < 0), "math-not-safe");
        require(0x0de0b6b3a7640000);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_e = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_e); // staticcall
        require(!ret0.length < 0x20);
        var_e = 0;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }Unresolved_852a12e3(var_e); // call
        require(!ret0.length < 0x20);
        require(var_d.length == 0);
        var_e = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).Unresolved_70a08231(var_e); // staticcall
        require(!ret0.length < 0x20);
        require(!var_d.length == var_d.length);
        var_e = address(msg.sender);
        uint256 var_f = 0;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_f ether }Unresolved_a9059cbb(var_e); // call
        require(!(ret0.length < 0x20), "not enough tkn to Transfer");
        require(var_d.length, "not enough tkn to Transfer");
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        uint256 var_i = 0;
        emit LogWithdrawToken(address(arg0), address(arg1), 0);
        var_e = 0;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: var_i ether }redeemUnderlying(var_e); // call
        require(!ret0.length < 0x20);
        require(var_d.length == 0);
        require(!(address(this).balance) == (address(this).balance));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(0);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - (storage_map_m[var_a] - 0x01);
        var_i = 0;
        emit LogWithdrawToken(address(arg0), address(arg1), 0);
        require(var_d.length);
        require(address(arg0) == (address(ethAddr / 0x01)));
        var_e = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).balanceOf(var_e); // staticcall
        require(!ret0.length < 0x20);
        var_e = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: var_i ether }redeemUnderlying(var_e); // call
        require(!ret0.length < 0x20);
        require(var_d.length == 0);
        var_e = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).balanceOf(var_e); // staticcall
        require(!ret0.length < 0x20);
        require(!var_d.length == var_d.length);
        var_e = address(msg.sender);
        var_f = arg2;
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: var_i ether }transfer(var_e, var_f); // call
        require(!(ret0.length < 0x20), "not enough tkn to Transfer");
        require(var_d.length, "not enough tkn to Transfer");
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - ((0 + (var_d.length / 0x02)) / var_d.length);
        var_a = address(arg1);
        storage_map_m[var_a] = storage_map_m[var_a] - ((0 + (var_d.length / 0x02)) / var_d.length);
        emit LogWithdrawToken(address(arg0), address(arg1), arg2);
        var_e = arg2;
        require(address(arg1).code.length);
        (bool success, bytes memory ret0) = address(arg1).{ value: 0 ether }redeemUnderlying(var_e); // call
        require(!(ret0.length < 0x20), "something went wrong");
        require(var_d.length == 0, "something went wrong");
        require(!(address(this).balance == (address(this).balance)), "something went wrong");
    }
}