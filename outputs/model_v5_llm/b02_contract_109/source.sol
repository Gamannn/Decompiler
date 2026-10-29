pragma solidity ^0.6.0;

contract Bank {
    mapping (address => uint256) public balances;
    uint256 public constant minDeposit = 1 ether / 100;
    address private owner;
    event Deposit(address indexed _from, uint256 _value);
    event Withdrawal(address indexed _to, uint256 _value);

    function withdraw(uint256 _amount) public {
        require(balances[msg.sender] >= _amount, "Insufficient funds");

        if (!msg.sender.call.value(_amount)()) return;
        balances[msg.sender] -= _amount;
        emit Withdrawal(msg.sender, _amount, gasleft(), block.number, "Withdraw");
    }
    function deposit() payable external {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
    }
}
