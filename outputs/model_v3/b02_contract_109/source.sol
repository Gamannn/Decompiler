pragma solidity ^0.6.0;

contract Bank {
    mapping(address => uint256) public balances;
    uint256 constant public minDeposit = 1 ether / 100;

    function withdraw(uint256 amount) external {
        require(amount <= balances[msg.sender], "Insufficient funds");
        msg.sender.transfer(amount);
        balances[msg.sender] -= amount;
        emit Withdraw(msg.sender, amount);
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minind deposit met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
    }
}
