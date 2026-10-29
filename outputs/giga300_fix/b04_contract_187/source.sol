pragma solidity ^0.4.23;

contract Lambos {
    address owner;
    event LogBuy(address indexed buyer, uint value);
    event LogBuy(uint amountWei);

    function () external payable {
        emit LogBuy(msg.sender, msg.value);
    }
    function buyLambo() public payable {

    	require((now <= 1519999999 && msg.sender == owner));
    	emit LogBuy(address(this).balance);
    	msg.sender.transfer(address(this).balance);

    }
}

