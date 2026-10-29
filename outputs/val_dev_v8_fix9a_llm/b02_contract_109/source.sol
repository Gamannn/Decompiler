pragma solidity ^0.6.0;

contract Bank {
    mapping (address => uint256) public balances;
    uint256 constant public minDeposit = 1 ether / 100;
    address payable owner;
    event Deposit(address indexed sender, uint amount);
    event Withdrawal(address indexed receiver, uint amount);

    function withdraw(uint amount) external {
        require(balances[msg.sender] >= amount, "Insufficient funds");
        if (!msg.sender.call{value: amount, gas: 20000}()) return;
        balances[msg.sender] -= amount;
        owner.transfer(amount);
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        owner.transfer(msg.value);
    }
}

