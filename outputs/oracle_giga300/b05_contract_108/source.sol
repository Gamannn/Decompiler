pragma solidity ^0.4.15;

contract EthMessage {
    address public owner;
    uint public constant BASEPRICE = 0.01 ether;
    uint public currentPrice = 0.01 ether;
    string public message = "";
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier requiresPayment () {
        require(msg.value >= currentPrice);
        if (msg.value > currentPrice) {
            msg.sender.transfer(msg.value - currentPrice);
        }
        currentPrice += BASEPRICE;
        _;
    }

    function transferOwnership(address newOwner) onlyOwner public {
      require(newOwner != address(0));
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
    function removeMessage() onlyOwner public {
        message = "";
    }
    function putMessage(string messageToPut) public requiresPayment payable {
        if (bytes(messageToPut).length > 255) {
            revert();
        }
        message = messageToPut;
    }
    function withdraw() public payable onlyOwner {
        msg.sender.transfer(this.balance);
    }
}

