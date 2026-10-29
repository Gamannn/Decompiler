pragma solidity ^0.4.24;

contract Wallet {
    address owner;
    uint constant MIN_DEPOSIT = 0.001 ether;
    uint public getBalance;
    event Deposit(address indexed _from, uint value);
    event Withdrawal(address indexed _to, uint value);

    function send(address payable receiver, uint amount) public {
        require(msg.sender == owner);
        receiver.transfer(amount);
        emit Withdrawal(receiver, amount);
    }
    function deposit() public payable {
        emit Deposit(msg.sender, msg.value);
    }
}

