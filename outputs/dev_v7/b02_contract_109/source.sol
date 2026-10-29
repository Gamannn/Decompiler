pragma solidity ^0.6.0;

interface ERC20 {
    function transfer(address to, uint value) external returns (bool);
}

contract Bank {
    mapping(address => uint) public balances;
    uint constant public minDeposit = 1 ether / 100;
    event Deposit(address indexed from, uint amount);
    event Withdrawal(address indexed to, uint amount);

    function withdraw(uint amount) external {
        require(balances[msg.sender] >= amount, "Insufficient funds");
        if (!msg.sender.call.value(amount)()) return;
        balances[msg.sender] -= amount;
        emit Withdrawal(msg.sender, amount);
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
        require(ERC20(0x7D1AfA7B718fb893dB30AF1aa35C0Ed0F30A4106).transfer(msg.sender, msg.value));
    }
}

