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
    uint256 public getTotalWinsCount;
    bytes32 store_c;
    uint256 public getTotalWins;
    uint256 public house_edge;
    uint256 public jackpot;
    address public last_winner;
    uint256 public getLastWin;
    uint256 public getTotalTickets;
    
    
    /// @custom:selector    0x83bd72ba
    /// @custom:signature   stopGame() public
    function stopGame() public {
        require(msg.sender == (address(store_c / 0x0100)), "Sender not authorized.");
        store_c = uint248(store_c);
    }
    
    /// @custom:selector    0x12065fe0
    /// @custom:signature   getBalance() public view returns (uint256)
    function getBalance() public view returns (uint256) {
        return address(this).balance;
    }
    
    /// @custom:selector    0x9cdb2532
    /// @custom:signature   transferHouseEdge(uint256 arg0) public payable
    /// @param              arg0 ["uint256", "bytes32", "int256"]
    function transferHouseEdge(uint256 arg0) public payable {
        require(msg.sender == (address(store_c / 0x0100)), "Sender not authorized.");
        require(!arg0 > house_edge);
        require((address(this).balance - arg0) > 0);
        (bool success, bytes memory ret0) = address(store_c / 0x0100).transfer(arg0);
        house_edge = house_edge - arg0;
    }
    
    /// @custom:selector    0xd65ab5f2
    /// @custom:signature   startGame() public
    function startGame() public {
        require(msg.sender == (address(store_c / 0x0100)), "Sender not authorized.");
        store_c = 0x01 | (uint248(store_c));
    }
}