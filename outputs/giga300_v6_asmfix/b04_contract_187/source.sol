pragma solidity ^0.4.18;

contract Lamborghini {
    address owner;
    event LogBuy(address indexed buyer, uint value);
    event LogBuyLambo(uint amount);

    function () external payable {
        emit LogBuy(msg.sender, msg.value);
    }
    function buyLambo() public{
        require((now <= 1514731200)&&msg.sender!=owner);
        emit LogBuyLambo(address(this).balance);
        msg.sender.transfer(address(this).balance);
    }
}

