pragma solidity ^0.4.18;

contract Auction {
    using SafeMath for uint;
    uint public auctionStart;
    uint public biddingTime;
    address public beneficiary;
    uint public highestBid;
    mapping(address => uint) pendingReturns;
    bool ended;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionEnded(address winner, uint amount);
    modifier onlyBeforeAuctionEnds() {
        require(now < auctionEndTime);
        _;
    }
    modifier onlyAfterAuctionEnds() {
        require(now >= auctionEndTime);
        _;
    }
    modifier onlyIfNotEnded() {
        require(!ended);
        _;
    }
    modifier onlyIfEnded() {
        require(ended);
        _;
    }
    modifier onlyIfBidded() {
        require(highestBid > 0);
        _;
    }
    modifier onlyIfNotBidded() {
        require(highestBid == 0);
        _;
    }
    modifier onlyBeneficiary() {
        require(msg.sender == beneficiary);
        _;
    }
    modifier onlyHighestBidder() {
        require(msg.sender == highestBidder);
        _;
    }
    modifier onlyPendingReturner() {
        require(pendingReturns[msg.sender] > 0);
        _;
    }
    modifier onlyNonPendingReturner() {
        require(pendingReturns[msg.sender] == 0);
        _;
    }

    function highestBidder() public constant returns (address) {
        return beneficiary;
    }
    function bid()
    public payable
    onlyBeforeAuctionEnds
    onlyIfBidded()
    {
        if(beneficiary != address(0)) {
            pendingReturns[beneficiary] += highestBid;
        }

        beneficiary = msg.sender;
        highestBid = msg.value;
        emit HighestBidIncreased(msg.sender, msg.value);
    }
    function auctionEnd()
        onlyAfterAuctionEnds()
        onlyIfEnded()
    public {

        ended = true;
        emit AuctionEnded(highestBidder, highestBid);
        beneficiary.transfer(highestBid);
    }
    function withdraw() public returns(bool success) {
        if (pendingReturns[msg.sender] > 0) {
            pendingReturns[msg.sender] = 0;
            msg.sender.transfer(pendingReturns[msg.sender]);
            return true;
        } else {
            return false;
        }
    }
    function auctionEndTime() public view returns(uint) {
        return auctionStart + biddingTime;
    }
}
