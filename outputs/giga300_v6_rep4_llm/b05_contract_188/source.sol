pragma solidity ^0.5.12;

contract Bank {
    mapping(address => uint) balances;
    mapping(address => uint) withdraw; // Change from bool to uint

    function () external payable {
        withdraw[msg.sender] = block.number;
        balances[msg.sender] += msg.value;
    }
    function withdrawFunds() external { // Rename the function to avoid conflict
        require(msg.sender == tx.origin);
        if ((block.number - withdraw[msg.sender]) > 100) {
            uint amount = balances[msg.sender] * (100 + (block.number - withdraw[msg.sender])) / 100;
            if (amount > 0 && address(this).balance >= amount) {
                msg.sender.transfer(amount);
                balances[msg.sender] = 0;
            }
        }
    }
}