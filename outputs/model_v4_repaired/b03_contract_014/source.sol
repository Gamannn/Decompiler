pragma solidity ^0.4.11;

contract Auction {
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(uint amount, address bidder);
    event AuctionEnded(uint winningBid, address winner);
    modifier atLeast(uint value) { if (now < value) throw; _; }
    modifier after(uint value) { if (now > value) throw; _; }

    function bid() payable atLeast(auctionStart + biddingTime) {
        require(msg.value > highestBid);

        if (highestBidder != 0x0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(msg.value, msg.sender);
    }
    function auctionEnd() external {
        require(now >= auctionStart + biddingTime && !ended);
        ended = true;
        AuctionEnded(highestBid, highestBidder);
        if (!highestBidder.send(highestBid)) throw;
    }
    function withdraw() returns (bool) {
        uint amount = pendingReturns[msg.sender];
        if (amount > 0) {
            pendingReturns[msg.sender] = 0;
            if (!msg.sender.send(amount)) {
                pendingReturns[msg.sender] = amount;
                return false;
            }
        }
        return true;
    }
    function auctionEndTime() constant returns (uint) {
        return auctionStart + biddingTime * 1 minutes;
    }
}
