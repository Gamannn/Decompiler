pragma solidity ^0.4.18;

contract Auction {
    address owner;
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionEnded(address winner, uint amount);
    modifier onlyOwner { require(msg.sender == owner); _; }
    modifier onlyBefore(uint time) { require(now < time); _; }
    modifier onlyAfter(uint time) { require(now > time); _; }

    function bid()
        payable
        onlyBefore(auctionStart + biddingTime)
    {
        require(msg.value > highestBid);

        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(highestBidder, highestBid);
    }
    function auctionEnd()
        onlyAfter(auctionStart + biddingTime)
        external
    {
        require(!ended);
        ended = true;
        AuctionEnded(highestBidder, highestBid);
        highestBidder.transfer(highestBid);
    }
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
    function auctionEndTime() constant returns (uint) {
        return auctionStart + biddingTime;
    }
}
