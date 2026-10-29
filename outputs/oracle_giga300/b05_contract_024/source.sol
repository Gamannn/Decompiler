pragma solidity ^0.4.11;

contract TextMessage {
    address public owner;
    uint cost;
    bool public enabled;
    event UpdateCost(uint newCost);
    event UpdateEnabled(string newStatus);
    event NewText(string number, string message);
    modifier onlyOwner {
        if (msg.sender != owner) throw;
        _;
    }

    function enableContract() onlyOwner {
        enabled = true;
        UpdateEnabled("Texting has been enabled");
    }
    function withdraw() onlyOwner {
        owner.transfer(this.balance);
    }
    function pauseContract() onlyOwner {
        enabled = false;
        UpdateEnabled("Texting has been disabled");
    }
    function costWei() constant returns (uint) {
      return cost;
    }
    function changeCost(uint price) onlyOwner {
        cost = price;
        UpdateCost(cost);
    }
    function transferOwnership(address newOwner) onlyOwner {
        owner = newOwner;
    }
    function sendText(string phoneNumber, string textBody) public payable {
        if(!enabled) throw;
        if(msg.value < cost) throw;
        sendMsg(phoneNumber, textBody);
    }
    function sendMsg(string num, string body) internal {
        NewText(num,body);
    }
}

