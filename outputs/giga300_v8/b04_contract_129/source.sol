pragma solidity ^0.4.24;

contract Wallet {
    address owner;
    uint constant private MAX_SEND_AMOUNT = 1 ether;
    uint public getBalance;

    function () external payable {

        emit Deposit(msg.sender, msg.value);
    }
    function send(address _to, uint _amount) public {
        require(msg.sender == owner);

        _to.transfer(_amount);

        emit Send(_to, _amount);
    }
}

