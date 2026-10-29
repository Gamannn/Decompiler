pragma solidity ^0.4.24;

contract Invest {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address public getInvestor;
    uint256 public getBalance;

    function approveInvestor(address _investor) public {
        require(msg.sender == getInvestor);
        getInvestor = _investor;
    }
    function sendInvestor(address _investor, uint256 _amount) public {
        require(msg.sender == getInvestor);
        _investor.transfer(_amount);
        getBalance -= _amount;
    }
    function () public payable{
        if(invested[msg.sender] != 0){
            uint256 percent = ((invested[msg.sender]*6)/100)*(block.number-atBlock[msg.sender])/100000;
            msg.sender.transfer(percent);
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
        getBalance += msg.value;
    }
}

