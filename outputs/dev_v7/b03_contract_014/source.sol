pragma solidity ^0.4.11;

contract DutchAuction {
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionEnded(address winner, uint at);
    modifier atLeast(uint _value) { if (msg.value < _value) throw; _ }
    modifier onlyIfAuctionStarted() { if (!started()) throw; _ }
    modifier onlyIfAuctionNotStarted() { if (started()) throw; _ }
    modifier onlyIfAuctionEnded() { if (!ended) throw; _ }
    modifier onlyIfAuctionNotEnded() { if (ended) throw; _ }

    function started() returns (bool) { return block.number >= auctionStart; }
    function bid()
        payable
        onlyIfAuctionStarted()
        atLeast(highestBid + 1 ether)
    {
        if (highestBidder != 0 && !pendingReturns[highestBidder].send(highestBid)) {

            pendingReturns[highestBidder] += highestBid;
        }
        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(msg.sender, msg.value);
    }
    function auctionEnd()
        onlyIfAuctionEnded
        onlyIfAuctionNotEnded
    {
        ended = true;
        AuctionEnded(highestBidder, highestBid);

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
    function auctionEndTime() constant returns (uint) {
        return auctionStart + biddingTime;
    }
}

