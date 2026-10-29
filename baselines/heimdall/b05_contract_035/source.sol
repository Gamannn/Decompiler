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
    mapping(bytes32 => bytes32) storage_map_e;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_dcaf391e;
    address public unresolved_c973c2e3;
    address public unresolved_33caaa43;
    
    event Event_b90306ad();
    event Event_964b22b4();
    event Event_5bb2088d();
    
    /// @custom:selector    0x6e56dce5
    /// @custom:signature   Unresolved_6e56dce5() public
    function Unresolved_6e56dce5() public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(address(this).balance > 0);
        require(address(unresolved_c973c2e3));
        (bool success, bytes memory ret0) = address(unresolved_c973c2e3).transfer(address(this).balance);
    }
    
    /// @custom:selector    0x42966c68
    /// @custom:signature   Unresolved_42966c68(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_42966c68(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(arg0 > 0);
        require(!arg0 > unresolved_dcaf391e);
        unresolved_dcaf391e = unresolved_dcaf391e - arg0;
        emit Event_b90306ad(arg0);
    }
    
    /// @custom:selector    0xe2edfc20
    /// @custom:signature   Unresolved_e2edfc20(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_e2edfc20(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(0 < unresolved_dcaf391e);
        require(address(unresolved_c973c2e3));
        require(!arg0 > 0);
        address var_b = address(unresolved_c973c2e3);
        require(address(unresolved_33caaa43).code.length);
        (bool success, bytes memory ret0) = address(unresolved_33caaa43).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        emit Event_5bb2088d(address(unresolved_c973c2e3), arg0);
        var_b = address(unresolved_c973c2e3);
        var_c = unresolved_dcaf391e * 0x0de0b6b3a7640000;
        require(address(unresolved_33caaa43).code.length);
        (bool success, bytes memory ret0) = address(unresolved_33caaa43).{ value: 0 ether }Unresolved_a9059cbb(var_b, var_c); // call
        require(!ret0.length < 0x20);
        unresolved_dcaf391e = 0;
        emit Event_5bb2088d(address(unresolved_c973c2e3), arg0);
    }
    
    /// @custom:selector    0xc489744b
    /// @custom:signature   Unresolved_c489744b(address arg0, address arg1) public returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_c489744b(address arg0, address arg1) public returns (uint256) {
        address var_b = address(arg1);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        return var_c.length;
    }
    
    /// @custom:selector    0xfea7bcfb
    /// @custom:signature   Unresolved_fea7bcfb(uint256 arg0) public
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function Unresolved_fea7bcfb(uint256 arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        require(arg0 > 0);
        require(!(arg0 + unresolved_dcaf391e) < unresolved_dcaf391e);
        unresolved_dcaf391e = arg0 + unresolved_dcaf391e;
        emit Event_964b22b4(arg0);
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_e[var_b];
    }
    
    /// @custom:selector    0x19583b05
    /// @custom:signature   Unresolved_19583b05(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_19583b05(address arg0) public returns (bool) {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_c973c2e3 = (address(arg0)) | (uint96(unresolved_c973c2e3));
        return 0;
    }
    
    /// @custom:selector    0xf2fde38b
    /// @custom:signature   Unresolved_f2fde38b(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f2fde38b(address arg0) public {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        unresolved_8da5cb5b = (address(arg0)) | (uint96(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x64e2ec50
    /// @custom:signature   Unresolved_64e2ec50(address arg0) public returns (bool)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_64e2ec50(address arg0) public returns (bool) {
        require(msg.sender == (address(unresolved_8da5cb5b)));
        address var_b = address(this);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_70a08231(var_b); // call
        require(!ret0.length < 0x20);
        var_b = address(unresolved_c973c2e3);
        require(address(arg0).code.length);
        (bool success, bytes memory ret0) = address(arg0).{ value: 0 ether }Unresolved_a9059cbb(var_b); // call
        require(!ret0.length < 0x20);
        return var_d.length;
    }
}