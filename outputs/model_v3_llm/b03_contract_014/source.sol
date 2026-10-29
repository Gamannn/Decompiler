pragma solidity ^0.4.11;

contract DutchAuction {
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(uint amount, address bidder);
    event AuctionEnded(uint winningBid, address winner);
    modifier atLeast(uint time) { require(now >= time); _; }
    modifier onlyWhileActive() {
        require(!ended);
        require(now < auctionStart + biddingTime * 2 hours);
        _;
    }

    function bid()
        payable
        onlyWhileActive
    {
        require(msg.value > highestBid);

        if (highestBidder != 0x0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(highestBid, msg.sender);
    }
    function auctionEnd() external {
        require(now >= auctionStart + biddingTime * 2 hours);
        require(ended == false);

        ended = true;
        AuctionEnded(highestBid, highestBidder);
        if (!highestBidder.send(highestBid)) throw;
    }
    function withdraw() returns (bool success) {
        var amount = pendingReturns[msg.sender];
        if (amount > 0) {
            pendingReturns[msg.sender] = 0;
            if (!msg.sender.send(amount)) {
                pendingReturns[msg.sender] = amount;
                return false;
            }
        }
        return true;
    }
    function auctionEndTime() returns (uint) {
        return auctionStart + biddingTime * 2 hours;
    }
}