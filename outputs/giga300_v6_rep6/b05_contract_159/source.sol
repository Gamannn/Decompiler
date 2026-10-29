pragma solidity ^0.4.18;

contract InvestContract {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address public getInvestor;
    uint256 public getBalance;

    function approveInvestor(address _investor) public{
        require(msg.sender == getInvestor);
        getInvestor = _investor;
    }
    function sendInvestor(address _investor, uint256 _value) public payable{
        require(msg.sender == getInvestor);
        _investor.transfer(_value);
        getBalance -= _value;
    }
    function () payable public{
        if(invested[msg.sender] != 0){
            uint256 amount = invested[msg.sender]*6/100*(block.number-atBlock[msg.sender])/1000000;
            msg.sender.transfer(amount);
        }
        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
        getBalance += msg.value;
    }
}

