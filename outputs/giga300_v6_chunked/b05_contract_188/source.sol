pragma solidity ^0.5.12;

contract Bank {
    mapping(address => uint) balances;
    mapping(address => bool) withdraw;

    function () external payable {
        withdraw[block.number] = true;
        balances[msg.sender] += msg.value;
    }
}

