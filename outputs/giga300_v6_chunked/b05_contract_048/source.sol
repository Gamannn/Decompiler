pragma solidity ^0.4.24;

contract EtherBank {
    address owner;
    modifier onlyOwner { if (msg.sender != owner) revert(); _ }

    function Withdraw() payable public {
    	owner.transfer(this.balance);
    }
    function Buy() payable public {}
}

