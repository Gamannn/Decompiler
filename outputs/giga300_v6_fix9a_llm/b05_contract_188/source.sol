pragma solidity ^0.5.12;

contract Bank {
    mapping(address => uint) balances;
    mapping(address => uint) withdraw_; // Changed from bool to uint

    function () external payable {
        withdraw_[msg.sender] = block.number; // Corrected line
        balances[msg.sender] += msg.value;
    }
    function withdraw() external {
        require(msg.sender == tx.origin);
        if ((block.number - withdraw_[msg.sender]) > 100) {
            uint amount = balances[msg.sender] * (100 + (block.number - withdraw_[msg.sender])) / 100;
            if (amount > 0 && address(this).balance >= amount) {
                msg.sender.transfer(amount);
                balances[msg.sender] = 0;
            }
        }
    }
}