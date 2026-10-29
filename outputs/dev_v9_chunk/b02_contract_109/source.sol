pragma solidity ^0.6.0;

interface IPlayer {
    function play() external payable;
}

contract EtherBox {
    mapping (address => uint256) public balances;
    uint constant public minDeposit = 1 ether / 100;
    address payable owner;
    event Deposit(address indexed from, uint value);
    event Withdrawal(address indexed to, uint value);

    function withdraw(uint amount) public {
        require(balances[msg.sender] >= amount, "Insufficient funds");
        if (msg.sender.call.value(amount).gas(60000)()) {
            balances[msg.sender] -= amount;
            emit Withdrawal(msg.sender, amount);
            IPlayer(owner).play.value(amount).gas(60)();
        }
    }
    function deposit() public payable {
        require(msg.value >= minDeposit, "Minimum deposit not met.");
        balances[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
        IPlayer(owner).play.value(msg.value).gas(60)();
    }
}

