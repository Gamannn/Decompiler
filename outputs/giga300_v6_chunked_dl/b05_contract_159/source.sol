pragma solidity ^0.4.18;

contract InvestContract {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address public getInvestor;
    uint256 public getBalance;

    function approveInvestor(address _getInvestor) public{
        require(msg.sender == getInvestor);
        getInvestor = _getInvestor;
    }
}

