pragma solidity ^0.4.11;

contract Auction {
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool auctionEnded = false;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionFinished(address winner, uint amount);

    function bid() payable {

      require(now <= auctionStart + biddingTime);

      require(msg.value > highestBid);

      if (highestBidder != 0) {
        pendingReturns[highestBidder] += highestBid;
      }

      highestBidder = msg.sender;
      highestBid = msg.value;
      HighestBidIncreased(msg.sender, msg.value);
    }
    function auctionEnd() payable {
        require(now >= auctionStart + biddingTime && !auctionEnded);

        require(!auctionEnded);
        auctionEnded = true;
        AuctionFinished(highestBidder, highestBid);
        highestBidder.transfer(highestBid);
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
