pragma solidity ^0.4.18;

contract Wallet {
    event Transfer(address indexed _to, uint256 amount);
    event Deposit(address indexed sender, uint256 amount);
    address owner;
    uint public getBalance;

    function () payable external{
        emit Deposit(msg.sender,msg.value);
    }
    function send(address _to, uint amount) public payable{
        require(msg.sender == owner);
        _to.transfer(amount);
        Transfer(_to,amount);
    }
}

