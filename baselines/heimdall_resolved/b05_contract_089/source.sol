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
    mapping(bytes32 => bytes32) storage_map_g;
    address public owner;
    address public realitio;
    uint256 store_b;
    mapping(bytes32 => bytes32) storage_map_c;
    mapping(bytes32 => bytes32) storage_map_d;
    uint256 store_f;
    
    event LogRequestArbitration(bytes32, uint256, address, uint256);
    event LogSetDisputeFee(uint256);
    event LogSetQuestionFee(uint256);
    event LogSetCustomDisputeFee(bytes32, uint256);
    event LogSetRealitio(address);
    
    /// @custom:selector    0x17299c04
    /// @custom:signature   setDisputeFee(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setDisputeFee(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        store_b = arg0;
        emit LogSetDisputeFee(arg0);
    }
    
    /// @custom:selector    0xa20dd43b
    /// @custom:signature   arbitration_bounties(bytes32 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function arbitration_bounties(bytes32 arg0) public view returns (uint256) {
        uint256 var_b = arg0;
        return storage_map_c[var_b];
    }
    
    /// @custom:selector    0xa829c3d1
    /// @custom:signature   requestArbitration(bytes32 arg0, uint256 arg1) public payable returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function requestArbitration(bytes32 arg0, uint256 arg1) public payable returns (bool) {
        uint256 var_a = arg0;
        require(0 < storage_map_d[var_a]);
        var_a = arg0;
        require(storage_map_d[var_a] > 0);
        var_a = arg0;
        storage_map_d[var_a] = msg.value + storage_map_d[var_a];
        require((msg.value + storage_map_d[var_a]) < storage_map_d[var_a]);
        uint256 var_d = arg0;
        require(address(realitio).code.length);
        (bool success, bytes memory ret0) = address(realitio).{ value: 0 ether }Unresolved_7f8d429e(var_d); // call
        require(!(ret0.length < 0x20), "The question must not have been finalized");
        require(!var_e.length, "The question must not have been finalized");
        emit LogRequestArbitration(arg0, msg.value, msg.sender, storage_map_d[var_a] - (msg.value + storage_map_d[var_a]));
        return 0;
        var_d = arg0;
        address var_h = msg.sender;
        uint256 var_i = arg1;
        require(address(realitio).code.length);
        (bool success, bytes memory ret0) = address(realitio).{ value: 0 ether }Unresolved_f6a94ecb(var_d, var_h, var_i); // call
        emit LogRequestArbitration(arg0, msg.value, msg.sender, 0);
        return 0x01;
    }
    
    /// @custom:selector    0x392f37e9
    /// @custom:signature   metadata() public view returns (bytes memory)
    function metadata() public view returns (bytes memory) {
        bytes1 var_a = 0x20 + (var_a + (0x20 * (((store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!bytes1(store_f)))) / 0x02) + 0x1f) / 0x20)));
        if (!(store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_f)))) / 0x02) {
            if (0x1f < (store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_f))) / 0x02)) {
                var_c = 0x05;
                if ((var_a + 0x20) + (store_f & (0xffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff + (0x0100 * (!store_f))) / 0x02) > (0x20 + (var_a + 0x20))) {
                    if (!var_a.length) {
                        return abi.encodePacked(0x20, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_g));
                        return abi.encodePacked(0x20, var_a.length);
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0x4df6ca2a
    /// @custom:signature   setQuestionFee(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function setQuestionFee(uint256 arg0) public {
        require(msg.sender == (address(owner)));
        uint256 var_b = arg0;
        require(address(realitio).code.length);
        (bool success, bytes memory ret0) = address(realitio).{ value: 0 ether }Unresolved_4df6ca2a(var_b); // call
        emit LogSetQuestionFee(arg0);
    }
    
    /// @custom:selector    0x79ca21a2
    /// @custom:signature   setRealitio(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function setRealitio(address arg0) public {
        require(msg.sender == (address(owner)));
        realitio = (address(arg0)) | (uint96(realitio));
        emit LogSetRealitio(address(arg0));
    }
    
    /// @custom:selector    0xdad901be
    /// @custom:signature   callWithdraw() public
    function callWithdraw() public {
        require(msg.sender == (address(owner)));
        require(address(realitio / 0x01).code.length);
        (bool success, bytes memory ret0) = address(realitio / 0x01).{ value: 0 ether }withdraw(); // call
    }
    
    /// @custom:selector    0x51cff8d9
    /// @custom:signature   withdraw(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function withdraw(address arg0) public {
        require(msg.sender == (address(owner)));
        (bool success, bytes memory ret0) = address(arg0).transfer(address(this).balance);
    }
    
    /// @custom:selector    0xd821f81a
    /// @custom:signature   Unresolved_d821f81a(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_d821f81a(uint256 arg0) public {
        uint256 var_a = 0x20 + (var_a + (0x20 * ((arg0 + 0x1f) / 0x20)));
        require(msg.sender == (address(owner)));
        var_d = 0x05;
        if (0x1f < var_a.length) {
            store_f = 0x01 + (var_a.length + var_a.length);
            if (!var_a.length) {
                if (!((var_a + 0x20) + var_a.length) > (var_a + 0x20)) {
                    if (!(keccak256(var_d) + ((0x1f + (((0x0100 * (!store_f)) - 0x01) & (store_f) / 0x02)) / 0x20)) > keccak256(var_d)) {
                    }
                }
            }
        }
    }
    
    /// @custom:selector    0xfe92049d
    /// @custom:signature   submitAnswerByArbitrator(bytes32 arg0, bytes32 arg1, address arg2) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    /// @param              arg2 ["address", "uint160", "bytes20", "int160"]
    function submitAnswerByArbitrator(bytes32 arg0, bytes32 arg1, address arg2) public {
        require(msg.sender == (address(owner)));
        uint256 var_a = arg0;
        storage_map_d[var_a] = 0;
        uint256 var_d = arg0;
        require(address(realitio).code.length);
        (bool success, bytes memory ret0) = address(realitio).{ value: storage_map_d[var_a] ether }Unresolved_fe92049d(var_d); // call
    }
    
    /// @custom:selector    0x4381a07b
    /// @custom:signature   setCustomDisputeFee(bytes32 arg0, uint256 arg1) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["uint256", "bytes32", "int256"]
    function setCustomDisputeFee(bytes32 arg0, uint256 arg1) public {
        require(msg.sender == (address(owner)));
        uint256 var_a = arg0;
        storage_map_d[var_a] = arg1;
        emit LogSetCustomDisputeFee(arg0, arg1);
    }
    
    /// @custom:selector    0xa22352e2
    /// @custom:signature   getDisputeFee(bytes32 arg0) public view returns (uint256)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function getDisputeFee(bytes32 arg0) public view returns (uint256) {
        uint256 var_a = arg0;
        if (0 < storage_map_d[var_a]) {
            var_a = arg0;
            return storage_map_d[var_a];
            return store_b;
        }
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   transferOwnership(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function transferOwnership(address arg0) public {
        require(msg.sender == (address(owner)));
        owner = (address(arg0)) | (uint96(owner));
    }
}