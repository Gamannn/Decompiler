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
    uint256 public returnWalletTxCount;
    bytes32 store_c;
    bytes32 store_b;
    
    event ExecutionFailure(address, uint256, bytes);
    event Execution(address, uint256, bytes);
    
    /// @custom:selector    0x6de725a3
    /// @custom:signature   Unresolved_6de725a3(uint256 arg0, address arg1, uint256 arg2, uint256 arg3) public returns (bool)
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    /// @param              arg1 ["address", "uint160", "bytes20", "int160"]
    /// @param              arg2 ["uint256", "bytes32", "int256"]
    /// @param              arg3 ["uint256", "bytes32", "int256"]
    function Unresolved_6de725a3(uint256 arg0, address arg1, uint256 arg2, uint256 arg3) public returns (bool) {
        require(!arg0 > 0x0100000000);
        require(!arg3 > 0x0100000000);
        var_a = var_a + (0x20 + (((0x1f + (arg3)) / 0x20) * 0x20));
        address var_f = address(msg.sender);
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).Unresolved_d9ea7ed5(var_f); // staticcall
        require(!ret0.length < 0x20);
        require(var_a.length == 0x01);
        var_f = store_c;
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).Unresolved_ec9614a1(var_f); // staticcall
        require(!ret0.length < 0x20);
        var_f = (0x20 + (0x20 + (0x20 + (0x20 + (0x04 + var_a))))) - (0x04 + var_a);
        require(!bytes1(var_a.length));
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).Unresolved_a334f5c4(var_f); // staticcall
        require(!ret0.length < 0x20);
        var_f = var_a.length;
        require(!bytes1(var_a.length));
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).Unresolved_19045a25(var_f); // staticcall
        require(!ret0.length < 0x20);
        require(!(address(var_a.length)) == (address(var_a.length)));
        (bool success, bytes memory ret0) = address(arg1).transfer(arg2);
        require(!bytes1(var_a.length));
        emit ExecutionFailure(address(arg1), arg2, (0x20 + (0x20 + var_a)) - var_a, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_q));
        returnWalletTxCount = returnWalletTxCount + 0x01;
        return 0x01;
        emit ExecutionFailure(address(arg1), 0x01, (0x20 + (0x20 + var_a)) - var_a, var_a.length);
        returnWalletTxCount = returnWalletTxCount + 0x01;
        return 0x01;
        require(!bytes1(var_a.length));
        emit Execution(address(arg1), arg2, (0x20 + (0x20 + var_a)) - var_a, var_a.length, (~((0x0100 ** (0x20 - (bytes1(var_a.length)))) - 0x01)) & (var_q));
        returnWalletTxCount = returnWalletTxCount + 0x01;
        return 0x01;
        emit Execution(address(arg1), 0x01, (0x20 + (0x20 + var_a)) - var_a, var_a.length);
        returnWalletTxCount = returnWalletTxCount + 0x01;
        return 0x01;
        require(address(store_b / 0x01).code.length);
        require(address(store_b / 0x01).code.length);
    }
    
    /// @custom:selector    0x61515334
    /// @custom:signature   returnUserAccountAddress() public returns (address)
    function returnUserAccountAddress() public returns (address) {
        var_b = store_c;
        require(address(store_b / 0x01).code.length);
        (bool success, bytes memory ret0) = address(store_b / 0x01).Unresolved_ec9614a1(var_b); // staticcall
        require(!ret0.length < 0x20);
        return address(var_c.length);
    }
}