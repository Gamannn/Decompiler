pragma solidity ^0.4.24;

contract Auction {
    address public owner;
    address public latestBidder;
    address public latestWinner;
    uint public endTime;
    uint public addTime;
    event Bid(address bidder, uint amount);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable {}
    function bid() payable public {

        require(msg.value == 0.001 ether);

        if(endTime == 0){
            endTime = now + addTime;
        }

        if(endTime != 0 && endTime > now){

            addTime -= 10;
            endTime = now + addTime;
            latestBidder = msg.sender;
            emit Bid(latestBidder, endTime, addTime, address(this).balance);
        }

        if(addTime == 0 || endTime <= now){

            latestWinner = latestBidder;
            addTime = 7200;
            endTime = now + addTime;
            latestBidder = msg.sender;
            emit Bid(latestBidder, endTime, addTime, ((address(this).balance / 20) * 17) + 0.001 ether);

            owner.transfer((address(this).balance / 20));
            latestWinner.transfer(((address(this).balance - 0.001 ether) / 10) * 8);
        }
    }
}

