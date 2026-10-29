pragma solidity ^0.4.11;

contract Auction {
    address public beneficiary;
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(uint amount, address bidder);
    event AuctionEnded(uint winner, uint amount);
    modifier atLeast(uint time) { require(now >= time); _; }
    modifier onlyWhileActive() {
        require(biddingTime > now - auctionStart);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == beneficiary);
        _;
    }

    function withdraw() returns (bool) {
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
    function auctionEndTime() returns (uint) {
        return auctionStart + biddingTime;
    }
    function bid()
        payable
        onlyWhileActive
    {
        require(msg.value > highestBid);

        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(highestBid, msg.sender);
    }
    function auctionEnd()
        onlyWhileActive
        atLeast(auctionStart + biddingTime * 2)
    public {

        if (!ended) {
            ended = true;
            AuctionEnded(highestBidder, highestBid);
            beneficiary.transfer(highestBid);
        }
    }
}

