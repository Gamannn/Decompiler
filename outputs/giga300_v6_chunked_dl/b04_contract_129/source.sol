pragma solidity ^0.4.18;

contract Wallet {
    address owner;
    uint public getBalance;

    function () external payable{
        emit Deposit(msg.sender,msg.value);
    }
    function send(address _to, uint amount) public payable{
        require(msg.sender == owner);
        _to.transfer(amount);
        emit Send(_to,amount);
    }
}

