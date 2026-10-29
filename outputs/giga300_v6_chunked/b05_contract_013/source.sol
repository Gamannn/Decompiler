pragma solidity ^0.6.1;

contract Withdrawable {
    address private _withdraw;
    modifier onlyWithdraw() {
        require(msg.sender == _withdraw);
        _;
    }

    function withdraw() external payable onlyWithdraw {
        _withdraw();
    }
    function _withdraw() internal {
        address(uint160(_withdraw)).transfer(address(this).balance);
    }
}

