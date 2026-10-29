pragma solidity ^0.4.11;

contract DutchAuction {
    address public beneficiary;
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionEnded(address winner, uint amount);
    modifier atLeast(uint _value) { if (msg.value < _value) throw; _; }
    modifier onlyOwner { if (msg.sender != beneficiary) throw; _; }
    modifier afterBlockTimestamp(uint _blockTimestamp) { if (block.timestamp <= _blockTimestamp) throw; _; }

    function withdraw() returns (bool success) {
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
    function bid()
        payable
        afterBlockTimestamp(auctionStart + biddingTime)
        atLeast(highestBid + 1 finney)
    {
        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(msg.sender, msg.value);
    }
    function auctionEnd()
        afterBlockTimestamp(auctionStart + biddingTime * 2)
    {
        if (ended) throw;
        ended = true;
        AuctionEnded(highestBidder, highestBid);
        if (!beneficiary.send(highestBid)) throw;
    }
}

