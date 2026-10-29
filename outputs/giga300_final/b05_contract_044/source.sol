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
    modifier atLeast(uint time) { require(now >= time); _; }
    modifier onlyWhileActive() {
        require(!ended);
        require(now < auctionStart + biddingTime * 2 hours);
        _;
    }
    modifier onlyAfterDeadline() {
        require(ended);
        _;
    }

    function withdraw() returns (bool success) {

        if (pendingReturns[msg.sender] > 0) {
            uint amount = pendingReturns[msg.sender];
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
        onlyWhileActive
    {
        require(msg.value > highestBid);

        if (highestBidder != 0x0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(msg.sender, msg.value);
    }
    function auctionEnd()
        onlyAfterDeadline
    public {

        ended = true;
        AuctionEnded(highestBidder, highestBid);
        if (!beneficiary.send(highestBid)) throw;
    }
}

