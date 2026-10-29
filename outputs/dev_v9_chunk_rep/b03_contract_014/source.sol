pragma solidity ^0.4.11;

contract ReserveAuction {
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool auctionClosed = false;
    event AuctionStarted();
    event AuctionEnded(address winner, uint amount);
    modifier atLeast(uint _value) { if (msg.value < _value) throw; _; }
    modifier onlyAfter(uint _time){ if (now < _time) throw; _; }
    modifier onlyBefore(uint _time){ if (now > _time) throw; _; }
    modifier onlyWhileOpen{ if (auctionClosed) throw; _; }
    modifier onlyOwnerOfHighestBidding{if(msg.sender != highestBidder)throw;_;}

    function bid()
        payable
        onlyBefore(auctionStart + biddingTime)
        atLeast(highestBid+1 wei)
    {
        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        AuctionStarted();
    }
    function auctionEnd()
        onlyAfter(auctionStart + biddingTime)
        onlyOwnerOfHighestBidding
    {
        auctionClosed = true;
        AuctionEnded(highestBidder, highestBid);

        if (!highestBidder.send(highestBid)) {

            pendingReturns[highestBidder] = highestBid;
        }
    }
    function withdraw()
        returns(bool)
    {

        var amount = pendingReturns[msg.sender];
        if (amount <= 0) return false;

        pendingReturns[msg.sender] = 0;

        if (!msg.sender.send(amount)) {
            pendingReturns[msg.sender] = amount;
            return false;
        } else {
            return true;
        }
    }
    function auctionEndTime() constant returns (uint){
        return auctionStart + biddingTime;
    }
}

