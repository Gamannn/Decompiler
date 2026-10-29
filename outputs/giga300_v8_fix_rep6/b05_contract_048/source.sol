pragma solidity ^0.4.24;

contract EthBank {
    address owner;
    modifier onlyOwner { if (msg.sender != owner) revert(); _; }

    function Withdraw() payable external {
    	owner.transfer(this.balance);
    }
    function Buy() payable external {}
}

