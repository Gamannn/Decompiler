pragma solidity ^0.4.25;

contract Gainz {
    address owner;
    mapping (address => uint) balances;
    mapping (address => uint) timestamp;

    function paymentDue(address userAddress) public view returns (uint) {
        uint blockDelta = block.number-timestamp[userAddress];
        return balances[userAddress]*2/100*(blockDelta)/6000;
    }
    function balanceOf(address userAddress) public view returns (uint) {
        return balances[userAddress];
    }
    function() external payable {
        owner.transfer(msg.value / 20);
        if (balances[msg.sender] != 0){
            msg.sender.transfer(paymentDue(msg.sender));
        }
        timestamp[msg.sender] = block.number;
        balances[msg.sender] += msg.value;
    }
}

