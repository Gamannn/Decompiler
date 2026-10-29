pragma solidity ^0.4.11;

contract Auction {
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionEnded(address winner, uint amount);
    modifier atLeast(uint _value) { if (msg.value < _value) throw; _; }
    modifier onlyAfter(uint _time) { if (now <= _time) throw; _; }

    function bid()
        payable
        atLeast(100 finney)
        beforeAuctionEnds
    {
        if (msg.value <= highestBid) throw;

        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(msg.sender, msg.value);
    }
    function beforeAuctionEnds() private onlyAfter(auctionStart + biddingTime) {

        if (!ended) {
            ended = true;
            AuctionEnded(highestBidder, highestBid);

            if (!highestBidder.send(highestBid)) {

                pendingReturns[highestBidder] = highestBid;
            }
        }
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

