pragma solidity ^0.4.18;

contract BlindAuction {
    address public owner;
    address public latestBidder;
    address public latestWinner;
    uint public endTime;
    uint public addTime;
    event AuctionStarted();
    event BidPlaced(address bidder, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () public payable {}
    function bid() payable public {

        require(msg.value == 0.1 ether);

        if(endTime == 0){
            endTime = now + addTime;
        }

        if(endTime != 0 && endTime > now){

            addTime -= 10 minutes;
            endTime = now + addTime;
            latestBidder = msg.sender;
            emit BidPlaced(latestBidder, msg.value);
        }else{

            latestWinner = latestBidder;
            addTime = 1 hours;
            endTime = now + addTime;
            latestBidder = msg.sender;
            emit BidPlaced(latestBidder, msg.value + 0.1 ether * 11);

            owner.transfer(address(this).balance / 14);
            latestWinner.transfer((address(this).balance - 0.1 ether) / 10);
        }
    }
}

