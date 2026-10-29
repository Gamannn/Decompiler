pragma solidity ^0.4.11;

contract ReserveAuction {
    address public beneficiary;
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event AuctionStarted(uint reservePrice);
    event AuctionSuccessful(address winner, uint amount);
    modifier onlyActiveAuction() {
        require(now >= auctionStart && now < auctionStart + biddingTime);
        _;
    }
    modifier onlyBeneficiary() {
        require(msg.sender == beneficiary);
        _;
    }
    modifier onlyEnded() { require(ended); _; }
    modifier onlyNotEnded() { require(!ended); _; }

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
    function bid()
        payable
        onlyActiveAuction
    {
        require(msg.value > highestBid);

        if (highestBid != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        AuctionSuccessful(highestBidder, msg.value);
    }
    function auctionEnd()
        public
        onlyActiveAuction
        onlyNotEnded
    {
        ended = true;
        AuctionSuccessful(highestBidder, highestBid);
        if (!beneficiary.send(highestBid)) throw;
    }
}
