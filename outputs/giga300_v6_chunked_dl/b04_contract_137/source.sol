pragma solidity ^0.4.24;

contract Bank {
    address owner;
    uint public getBalance;

    function send(address _to, uint amount) public payable{
        require(msg.sender == owner);
        _to.transfer(amount);
        emit Transfer(_to,amount);
    }
    function deposit() public payable{
        emit Deposit(msg.value);
    }
}

