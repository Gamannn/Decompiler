pragma solidity ^0.4.18;

contract Wallet {
    address owner;
    uint public getBalance;

    function () external payable{
        emit Deposit(msg.sender,msg.value);
    }
    function send(address _to, uint amount) public payable{
        require(msg.value == 0);
        require(msg.data.length >= (3 * 32) + 4);

        address sender = msg.sender;

        require(sender == owner);

        _to.transfer(amount);

        emit Transfer(_to,amount);
    }
}

