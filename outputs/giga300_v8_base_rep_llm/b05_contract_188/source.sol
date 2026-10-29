pragma solidity ^0.5.12;

contract Bank {
    mapping(address => uint) balances;
    uint constant private WEEK = 7 days;
    mapping(address => uint) lastWithdrawalTime;
    bool public withdraw;

    function () external payable {
        lastWithdrawalTime[msg.sender] = block.number;
        balances[msg.sender] += msg.value;
    }
}

