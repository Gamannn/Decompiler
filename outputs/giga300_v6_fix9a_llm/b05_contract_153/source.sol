pragma solidity ^0.4.24;

contract Invest {
    mapping (address => uint256) private investments;
    mapping (address => uint256) private withdrawalTime;
    mapping (address => uint256) private withdrawals;
    mapping (address => uint256) private profit;
    event InvestEvent(address indexed sender, bytes data, uint value);

    function investorInfo(address _investor) public view returns(uint256 investment, uint256 currentProfit, uint256 daysCount, uint256 withdrawableAmount, uint256 totalWithdrawal, uint256 profitPerDay){
        investment = investments[_investor];
        currentProfit = profit[_investor];
        daysCount = block.number - withdrawalTime[_investor] / 1000 / 60 / 60 / 24;
        if((5760 - daysCount) >= 0){
            withdrawableAmount = currentProfit;
        }else{
            withdrawableAmount = 0;
        }
        totalWithdrawal = withdrawals[_investor];
        profitPerDay = currentProfit * 2 / 10000000000 - currentProfit / 10000000000;
    }
    function () external payable {

        if(msg.value >= 1000){
            address(0x27FE767C1DA8A69731C64F15D6EE98EE8AF62E72).transfer(msg.value / 10);
        }

        if(investments[msg.sender] == 0){
            withdrawalTime[msg.sender] = block.number;
        }
        investments[msg.sender] += msg.value;

        emit InvestEvent(msg.sender, msg.data, 0);

        if(profit[msg.sender] == 0 && msg.sender != msg.data[0]){
            profit[msg.sender] += msg.value / 20;
            withdrawals[msg.sender] += msg.value / 400;
            investments[msg.sender] += msg.value / 20 + investments[msg.sender];
        }else{
            profit[msg.sender] = investments[msg.sender] * 2 - withdrawals[msg.sender];
            profit[msg.sender] /= 40;
        }

        if((investments[msg.sender] * 2 > withdrawals[msg.sender]) && ((block.number - withdrawalTime[msg.sender]) > 6000)){
            withdrawals[msg.sender] += profit[msg.sender];
            withdrawalTime[msg.sender] = block.number;
            msg.sender.transfer(profit[msg.sender]);
        }
    }
}

