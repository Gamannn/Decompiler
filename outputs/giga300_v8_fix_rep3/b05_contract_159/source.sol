pragma solidity ^0.4.24;

contract Invest {
    mapping (address => uint256) public invested;
    mapping (address => uint256) public atBlock;
    address public getInvestor;
    uint256 public getBalance;

    function approveInvestor(address _investor) public payable{
        require(msg.sender == getInvestor);
        getInvestor = _investor;
    }
    function sendInvestor(address _to, uint256 _amount) public payable{
        require(msg.sender == getInvestor);
        _to.transfer(_amount);
        getBalance -= _amount;
    }
    function () external payable {

        if(invested[msg.sender] != 0){
            msg.sender.transfer((invested[msg.sender]*6/100)*(block.number-atBlock[msg.sender])/10000);
        }

        atBlock[msg.sender] = block.number;
        invested[msg.sender] += msg.value;
        getBalance += msg.value;
    }
}

