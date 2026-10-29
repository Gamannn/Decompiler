pragma solidity ^0.4.11;

contract DutchAuction {
    address public beneficiary;
    uint public auctionStart;
    uint public biddingTime;
    address public highestBidder;
    uint public highestBid;
    mapping(address => uint256) pendingReturns;
    bool withdraw = false;
    event HighestBidIncreased(address bidder, uint amount);
    event AuctionEnded(address winner, uint amount);
    modifier onlyActiveAuction() { require(now >= auctionStart && now < auctionStart + biddingTime); _; }
    modifier onlyBeneficiary() { require(msg.sender == beneficiary); _; }
    modifier onlyHighestBidder() { require(msg.sender == highestBidder); _; }
    modifier onlyAfterDeadline() { require(now >= auctionStart + biddingTime); _; }

    function withdraw() returns(bool){
        if(pendingReturns[msg.sender] > 0){
            uint amount = pendingReturns[msg.sender];
            pendingReturns[msg.sender] = 0;
            if(!msg.sender.send(amount)){
                pendingReturns[msg.sender] = amount;
                return false;
            }
        }
        return true;
    }
    function auctionEndTime() constant returns(uint){
        return auctionStart + biddingTime;
    }
    function bid()
        payable
        onlyActiveAuction
    {
        require(msg.value > highestBid);

        if (highestBidder != 0) {
            pendingReturns[highestBidder] += highestBid;
        }

        highestBidder = msg.sender;
        highestBid = msg.value;
        HighestBidIncreased(msg.sender, msg.value);
    }
    function auctionEnd()
        onlyAfterDeadline
        onlyBeneficiary
    {
        require(!withdraw);
        withdraw = true;
        AuctionEnded(highestBidder, highestBid);
        if (!beneficiary.send(highestBid)) {
            revert();
        }
    }
}

