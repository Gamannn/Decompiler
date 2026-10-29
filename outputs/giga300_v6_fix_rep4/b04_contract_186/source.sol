pragma solidity ^0.4.18;

contract Auction {
    address public owner;
    address public latestBidder;
    address public latestWinner;
    uint public endTime;
    uint public addTime;
    event Bid(address bidder, uint amount);
    modifier onlyOwner { if (msg.sender != owner) revert(); _ }

    function () payable {}
    function bid() payable {
        require(msg.value == 0.001 ether);

        if(endTime == 0){
            endTime = now + addTime;
        }

        if(endTime > 0 && now > endTime){

            addTime -= 10;
            endTime = now + addTime;

            latestWinner = latestBidder;
            addTime = 5 minutes;
            endTime = now + addTime;

            latestBidder = msg.sender;
            Bid(latestBidder, endTime, addTime, this.balance);
            owner.transfer(this.balance / 20);
            latestWinner.transfer((this.balance - 0.001 ether) * 8 / 10);
        }else{
            return;
        }
    }
}

