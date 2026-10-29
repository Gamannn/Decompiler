pragma solidity ^0.6.0;

contract EtherBox {
    mapping (address => uint256) public balances;
    uint constant public minDeposit = 1 ether / 100;
    address payable owner;
    event Deposit(address indexed from, uint value);
    event Withdrawal(address indexed to, uint value);

    function withdraw(uint amount) external {
        require(balances[msg.sender] >= amount, "Insufficient funds");

        bool sent = msg.sender.send(amount);

        if(sent){
            balances[msg.sender] -= amount;
            owner.emit Withdrawal(msg.sender, amount, block.timestamp, "Withdraw");
        }
    }
    function deposit() external payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
    }
}

