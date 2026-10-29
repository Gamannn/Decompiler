pragma solidity ^0.5.10;

contract Drainer {
    address payable public implementation;
    bool public isPayable;

    function () external payable {}
    function drain() external {
        require(msg.sender == implementation);
        msg.sender.transfer(address(this).balance);
    }
}

