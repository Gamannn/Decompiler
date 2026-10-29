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
    address public highestBidder;
    address public beneficiary;
    uint256 public auctionEndTime;
    uint256 public biddingTime;
    bytes32 store_g;
    mapping(bytes32 => bytes32) storage_map_f;
    uint256 public highestBid;
    
    event AuctionEnded(address, uint256);
    event HighestBidIncreased(address, uint256);
    
    /// @custom:selector    0x1998aeef
    /// @custom:signature   bid() public payable
    function bid() public payable {
        require(!block.timestamp > (auctionEndTime + biddingTime));
        require(msg.value > highestBid);
        require(address(highestBidder / 0x01) == 0);
        address var_a = address(highestBidder / 0x01);
        storage_map_f[var_a] = storage_map_f[var_a] + highestBid;
        highestBidder = (address(msg.sender) * 0x01) | (uint96(highestBidder));
        highestBid = msg.value;
        emit HighestBidIncreased(address(msg.sender), msg.value);
        highestBidder = (address(msg.sender) * 0x01) | (uint96(highestBidder));
        highestBid = msg.value;
        emit HighestBidIncreased(address(msg.sender), msg.value);
    }
    
    /// @custom:selector    0x3ccfd60b
    /// @custom:signature   withdraw() public returns (bool)
    function withdraw() public returns (bool) {
        address var_a = address(msg.sender);
        if (!storage_map_f[var_a] > 0) {
            var_a = address(msg.sender);
            storage_map_f[var_a] = 0;
            (bool success, bytes memory ret0) = address(msg.sender).transfer(storage_map_f[var_a]);
            var_a = address(msg.sender);
            storage_map_f[var_a] = storage_map_f[var_a];
            return 0;
            return 0x01;
            return 0x01;
        }
    }
    
    /// @custom:selector    0x2a24f46c
    /// @custom:signature   auctionEnd() public
    function auctionEnd() public {
        require(!block.timestamp < (auctionEndTime + biddingTime));
        require(!bytes1(store_g / 0x01));
        store_g = (0x01 * 0x01) | (uint248(store_g));
        emit AuctionEnded(address(highestBidder / 0x01), highestBid);
        (bool success, bytes memory ret0) = address(beneficiary / 0x01).transfer(highestBid);
    }
}