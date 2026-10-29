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
    mapping(bytes32 => bytes32) storage_map_f;
    address public unresolved_6e66f6e9;
    uint256 public unresolved_a035b1fe;
    address public unresolved_8da5cb5b;
    uint256 public unresolved_7b3e5e7b;
    uint256 public unresolved_fab4969f;
    
    event Event_e842aea7();
    
    /// @custom:selector    0x83197ef0
    /// @custom:signature   Unresolved_83197ef0() public
    function Unresolved_83197ef0() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        selfdestruct(address(unresolved_8da5cb5b));
    }
    
    /// @custom:selector    0x70a08231
    /// @custom:signature   Unresolved_70a08231(address arg0) public view returns (uint256)
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_70a08231(address arg0) public view returns (uint256) {
        address var_b = address(arg0);
        return storage_map_f[var_b];
    }
    
    /// @custom:selector    0xf5074f41
    /// @custom:signature   Unresolved_f5074f41(address arg0) public
    /// @param              arg0 ["address", "uint160", "bytes20", "int160"]
    function Unresolved_f5074f41(address arg0) public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        selfdestruct(address(arg0));
    }
    
    /// @custom:selector    0xfd6b7ef8
    /// @custom:signature   Unresolved_fd6b7ef8() public
    function Unresolved_fd6b7ef8() public {
        require(address(unresolved_8da5cb5b) == (address(msg.sender)));
        unresolved_fab4969f = 0;
        emit Event_e842aea7(address(unresolved_8da5cb5b), unresolved_fab4969f, 0);
        (bool success, bytes memory ret0) = address(unresolved_8da5cb5b).transfer(unresolved_fab4969f);
    }
}