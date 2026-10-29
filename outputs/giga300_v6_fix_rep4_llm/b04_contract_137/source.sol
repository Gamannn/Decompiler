pragma solidity ^0.4.24;

contract Bank {
    event Transfer(address, uint256);
    address owner;
    uint public getBalance;
    event onDeposited(uint amount);

    function send(address _to, uint amount) public payable{
        require(msg.sender == owner);
        _to.transfer(amount);
        emit Transfer(_to,amount);
    }
    function deposit() payable public{
        emit onDeposited(msg.value);
    }
}

