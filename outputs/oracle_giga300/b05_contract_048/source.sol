pragma solidity ^0.4.21;

contract Hellina {
    address owner;

    function Withdraw(){
        owner.transfer(address(this).balance);
    }
    function Buy() payable{

    }
}

