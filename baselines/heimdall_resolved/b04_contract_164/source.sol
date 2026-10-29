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
    uint256 mnefeeb;
    mapping(bytes32 => bytes32) storage_map_w;
    mapping(bytes32 => bytes32) storage_map_c;
    uint256 public systemNumber;
    address store_v;
    uint256 store_x;
    address public mne;
    uint256 public maxNumber;
    uint256 public ticketsSold;
    bytes32 store_s;
    address store_z;
    uint256 public stakeHoldersfee;
    uint256 public ethfee;
    address public rng;
    bytes32 store_f;
    uint256 public percentWin;
    bytes32 store_m;
    mapping(bytes32 => bytes32) storage_map_aa;
    bytes32 store_k;
    uint256 public mnefee;
    uint256 store_y;
    bytes32 store_e;
    bytes32 store_b;
    address public owner;
    uint256 public previousEndPeriod;
    uint256 public totalSentToStakeHolders;
    bytes32 store_q;
    uint256 public totalPaidOut;
    
    event Numbers(address, uint256[], string);
    
    /// @custom:selector    0x50bb1c50
    /// @custom:signature   lostTickets(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function lostTickets(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_b);
        var_a = 0x12;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xa027bf4d
    /// @custom:signature   lostTimestamp(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function lostTimestamp(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_e);
        var_a = 0x13;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xa9ff0238
    /// @custom:signature   winnerTimestamp(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function winnerTimestamp(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_f);
        var_a = 0x10;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0xa4921fcd
    /// @custom:signature   updateMNEContract(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function updateMNEContract(address arg0) public {
        require(!msg.sender == (address(owner)));
        mne = (address(arg0)) | (uint96(mne));
    }
    
    /// @custom:selector    0xdfcab417
    /// @custom:signature   winnerTickets(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function winnerTickets(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_k);
        var_a = 0x0e;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x93ae7dd1
    /// @custom:signature   winnerETHAmount(uint256 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function winnerETHAmount(uint256 arg0) public view returns (uint256) {
        require(arg0 < store_m);
        var_a = 0x0f;
        return storage_map_c[var_a];
    }
    
    /// @custom:selector    0x7cbc4eb6
    /// @custom:signature   lost(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function lost(uint256 arg0) public view returns (address) {
        require(arg0 < store_q);
        var_a = 0x11;
        return address(storage_map_c[var_a]);
    }
    
    /// @custom:selector    0xd2278261
    /// @custom:signature   updateMaxNumber(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function updateMaxNumber(uint256 arg0) public {
        require(!msg.sender == (address(owner)));
        maxNumber = arg0;
    }
    
    /// @custom:selector    0xd0c3454a
    /// @custom:signature   updateSystemNumber(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function updateSystemNumber(uint256 arg0) public {
        require(!msg.sender == (address(owner)));
        systemNumber = arg0;
    }
    
    /// @custom:selector    0x1cbeae5e
    /// @custom:signature   winner(uint256 arg0) public view returns (address)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function winner(uint256 arg0) public view returns (address) {
        require(arg0 < store_s);
        var_a = 0x0d;
        return address(storage_map_c[var_a]);
    }
    
    /// @custom:selector    0x3838aed1
    /// @custom:signature   transferFundsOut() public
    function transferFundsOut() public {
        require(!msg.sender == (address(owner)));
        (bool success, bytes memory ret0) = address(msg.sender).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x68ea307c
    /// @custom:signature   BuyTickets(address arg0, uint256[] arg1) public payable returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function BuyTickets(address arg0, uint256[] arg1) public payable returns (uint256) {
        require(!arg1 > 0x0100000000);
        var_c = msg.data[36:36];
        require(msg.sender == (address(mne)));
        require(!block.timestamp > previousEndPeriod);
        var_a = var_a + (0x20 + (0x20 * (var_e)));
        require(!var_c);
        var_c = this.code[4612:4612];
        require(var_a.length);
        var_g = var_c;
        require(address(rng).code.length);
        (bool success, bytes memory ret0) = address(rng).Unresolved_e7026b23(var_g); // staticcall
        var_a = var_a + (uint248(ret0.length + 0x1f));
        require(!(ret0.length < 0x40), "Error While Executing Payment.");
        require(!(var_a.length > 0x0100000000), "Error While Executing Payment.");
        require(!(((var_a + var_a.length) + 0x20) > (var_a + ret0.length)), "Error While Executing Payment.");
        require(!((var_k > 0x0100000000) | (((var_a + var_a.length) + 0x20) + (var_k * 0x20) > (var_a + ret0.length))), "Error While Executing Payment.");
        require(!(0 < (0x20 * (var_k))), "Error While Executing Payment.");
        var_a = (0x20 * (var_m)) + (0x20 + var_a);
        require(!(var_c), "Error While Executing Payment.");
        require(!(0 < (var_a.length * 0x20)), "Error While Executing Payment.");
        emit Numbers(msg.sender, 0x40, ((var_a.length * 0x20) + (var_a + 0x60)) - var_a, var_a.length, 0x08, 0x596f7520574f4e21000000000000000000000000000000000000000000000000);
        require(0x64, "Error While Executing Payment.");
        (bool success, bytes memory ret0) = address(arg0).transfer(((address(this).balance * percentWin) / 0x64) - stakeHoldersfee);
        totalPaidOut = (((address(this).balance * percentWin) / 0x64) - stakeHoldersfee) + totalPaidOut;
        store_s = store_s + 0x01;
        store_v = (address(arg0)) | (uint96(store_v));
        require(var_a.length, "Not enough ETH.");
        store_k = 0x01 + store_k;
        var_t = 0x0e;
        storage_map_w[var_t] = var_u;
        store_m = 0x01 + store_m;
        store_x = ((address(this).balance * percentWin) / 0x64) - stakeHoldersfee;
        store_f = store_f + 0x01;
        store_y = block.timestamp;
        ticketsSold = ticketsSold + (var_c);
        require(!(msg.value < (ethfee * (var_c))), "Not enough ETH.");
        require(address(mne).code.length);
        (bool success, bytes memory ret0) = address(mne).{ value: (msg.value * stakeHoldersfee) / 0x64 }Payment(); // call
        totalSentToStakeHolders = ((msg.value * stakeHoldersfee) / 0x64) + totalSentToStakeHolders;
        return mnefee * (var_c);
        store_q = store_q + 0x01;
        store_z = (address(arg0)) | (uint96(store_z));
        if (var_a.length) {
            store_b = 0x01 + store_b;
            var_t = 0x12;
            storage_map_aa[var_t] = var_u;
            store_e = store_e + 0x01;
            mnefeeb = block.timestamp;
            require(var_a.length);
        }
        assembly { addr := create(0, var_a, 0x60 + ((0x0344 + var_a) - var_a)) }
        require(240);
    }
    
    /// @custom:selector    0x22429085
    /// @custom:signature   updateFees(uint256 arg0, uint256 arg1, uint256 arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    function updateFees(uint256 arg0, uint256 arg1, uint256 arg2) public {
        require(!msg.sender == (address(owner)));
        stakeHoldersfee = arg0;
        mnefee = arg1;
        ethfee = arg2;
    }
}