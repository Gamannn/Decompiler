pragma solidity ^0.4.11;

contract DutchAuction {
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

    function bid() payable atLeast(highestBid) onlyAfter(auctionStart + biddingTime) {

        require(!ended);

        uint amount = msg.value;
        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = amount;

        HighestBidIncreased(msg.sender, amount);
    }
    function auctionEnd() external {
        if (now < auctionStart + biddingTime) throw;
        if (ended) throw;
        ended = true;
        AuctionEnded(highestBidder, highestBid);
        if (!highestBidder.send(highestBid)) {
            pendingReturns[highestBidder] += highestBid;
        }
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
        return auctionStart + biddingTime;
    }
}

