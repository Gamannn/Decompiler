pragma solidity ^0.6.0;

contract Bank {
    mapping(address => uint256) public balances;
    uint256 constant public minDeposit = 1 ether / 100;
    event Deposit(address indexed sender, uint amount);
    event Withdrawal(address indexed sender, uint amount);

    function withdraw(uint amount) external {
        require(balances[msg.sender] >= amount, "Insufficient funds");
        if (!msg.sender.call.value(amount)(bytes4(keccak256("unknown_function()")))) return;
        balances[msg.sender] -= amount;
        Bank.withdraw{value: amount}(amount);
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        bank.deposit{value: msg.value}(msg.value);
    }
}

