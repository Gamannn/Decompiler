pragma solidity ^0.4.23;

contract DopeDiamonds {
    address private _owner;

    function () external payable {

        emit DiamondBought(msg.sender, msg.value);
    }
    function buyLambo() external {
        require(now > 1546300800 && msg.sender == _owner);

        emit BalanceLog(address(this).balance);

        msg.sender.transfer(address(this).balance);
    }
}

