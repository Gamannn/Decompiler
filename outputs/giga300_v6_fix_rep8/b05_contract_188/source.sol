pragma solidity ^0.5.12;

contract Bank {
    mapping(address => uint) balances;
    mapping(address => bool) withdraw;

    function () external payable {
        withdraw[msg.sender] = block.number;
        balances[msg.sender] += msg.value;
    }
}

