pragma solidity 0.6.0;

contract SafeBank {
    uint public constant minDeposit = 300 finney;
    mapping (address => uint) public balances;
    Log transferLog;

    function withdraw(uint amount) public {
        require(amount <= balances[msg.sender], "Insufficient funds");

        (bool success,) = msg.sender.call.value(amount)("");
        if(success) {
            balances[msg.sender] -= amount;
            transferLog.register(msg.sender, amount, "Withdraw");
        }
    }
    function deposit() public payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");

        balances[msg.sender] += msg.value;
        transferLog.register(msg.sender, msg.value, "Deposit");
    }
}
