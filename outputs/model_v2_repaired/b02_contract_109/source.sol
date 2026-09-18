pragma solidity ^0.6.0;

contract DepositContract {
    mapping(address => uint256) public balances;
    uint256 constant public minDeposit = 1 ether;
    event Deposit(address indexed sender, uint256 amount);
    event Withdrawal(address indexed receiver, uint256 amount);

    function withdraw(uint256 _amount) external {
        require(_amount <= balances[msg.sender], "Insufficient funds");
        msg.sender.transfer(_amount);
        balances[msg.sender] -= _amount;
        emit Withdrawal(msg.sender, _amount);
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minium deposit not met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
    }
}
