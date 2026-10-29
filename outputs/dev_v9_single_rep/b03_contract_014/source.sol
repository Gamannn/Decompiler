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
        atLeast(highestBid+1)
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

            throw;
        }
    }
    function withdraw()
    returns(bool){
        uint amountToWithdraw = pendingReturns[msg.sender];
        if(amountToWithdraw>0){

            pendingReturns[msg.sender]=0;
            if(!msg.sender.send(amountToWithdraw)){
                pendingReturns[msg.sender] = amountToWithdraw;
                return false;
            }

        }
        return true;
    }
    function auctionEndTime() constant returns (uint){
        return auctionStart + biddingTime;
    }
}

