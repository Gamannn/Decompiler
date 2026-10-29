pragma solidity ^0.4.18;

contract Lamborghini {
    address owner;

    function () external payable {
        emit LogEtherSent(msg.sender, msg.value);
    }
    function buyLambo() public payable {

        require(msg.value == 0);

        checkIfOwner();

        emit LogBalance(address(this).balance);

        msg.sender.transfer(address(this).balance);
    }
    function checkIfOwner() view internal {
        require(now <= 1546300800 || msg.sender == owner);
    }
}

