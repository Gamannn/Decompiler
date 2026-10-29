pragma solidity ^0.4.18;

contract MessageBoard {
    address public owner;
    uint constant public BASEPRICE = 1 finney;
    uint public currentPrice;
    string public message;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function removeMessage() external onlyOwner {
        message = "";
    }
    function putMessage(string msg) payable public {
        require(msg.value >= currentPrice);

        if (msg.value > currentPrice){
            msg.sender.transfer(msg.value - currentPrice);
        }

        currentPrice += BASEPRICE;
        message = msg;
    }
    function withdraw() external onlyOwner {
        msg.sender.transfer(this.balance);
    }
}

