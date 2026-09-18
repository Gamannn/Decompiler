pragma solidity ^0.6.0;

contract Bank {
    mapping (address => uint256) public balances;
    uint256 constant public minDeposit = 1 ether / 100;
    event Deposit(address indexed user, uint256 amount);
    event Withdrawal(address indexed user, uint256 amount);

    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient funds");
        msg.sender.transfer(amount);

        if (!msg.sender.call.gas(100000)("")) return;

        balances[msg.sender] -= amount;
        emit Withdrawal(msg.sender, amount);
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minimium deposit not met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
    }
}
