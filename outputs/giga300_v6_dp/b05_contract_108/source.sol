pragma solidity ^0.4.18;

contract MessageBoard {
    event OwnershipTransferred(address owner, address newOwner);
    address public owner;
    uint constant public BASEPRICE = 1 ether / 1000;
    uint public currentPrice = BASEPRICE;
    string public message;
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) external onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function removeMessage() external onlyOwner {
        clear();
    }
    function clear() internal {
        message = "";
    }
    function putMessage(string newMessage) payable {
        require(msg.value >= currentPrice);

        if (msg.value > currentPrice) {
            msg.sender.transfer(msg.value - currentPrice);
        }

        currentPrice += BASEPRICE;
        require(bytes(newMessage).length <= 255);
        message = newMessage;
    }
    function withdraw() external onlyOwner {
        msg.sender.transfer(this.balance);
    }
}

