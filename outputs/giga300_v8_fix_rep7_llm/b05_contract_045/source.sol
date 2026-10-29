pragma solidity ^0.5.10;

contract Delegator {
    address payable public implementation;
    bool public isPayable;
    modifier onlyDelegator() {
        require(msg.sender == address(this));
        _;
    }

    function () external payable {}
    function drain() external onlyDelegator {
        (bool success,) = msg.sender.call.value(address(this).balance).gas(30000)("");
        require(success);
    }
}