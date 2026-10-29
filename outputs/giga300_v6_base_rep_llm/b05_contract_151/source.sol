pragma solidity ^0.4.24;

contract Invest {
    mapping (address => uint256) private investments;
    mapping (address => uint256) private withdrawalTime;
    mapping (address => uint256) private withdrawals;
    mapping (address => uint256) private profit;
    event InvestEvent(address indexed sender, bytes data, uint value);

    function investorInfo(address _investor) public view returns(uint256 investment, uint256 profit, uint256 withdrawal, uint256 daysPassed, uint256 currentProfit){
        investment = investments[_investor];
        profit = this.profit(_investor);
        withdrawal = withdrawals[_investor];
        daysPassed = safeSub(block.number, withdrawalTime[_investor]) / 1000 / 60 / 60 / 24;
        if(daysPassed >= 1400){
            daysPassed = 1400;
        }
        currentProfit = profit;
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function () external payable {

        if(msg.value >= 1000){
            address(0x27FE767C1DA8A69731C64F15D6EE98EE8AF62E72).transfer(msg.value/10);
        }

        if(investments[msg.sender] == 0){
            withdrawalTime[msg.sender] = block.number;
        }
        investments[msg.sender] += msg.value;

        emit InvestEvent(msg.sender, msg.data, 0);

        if(profit[msg.sender] == 0 && msg.sender != msg.data[0]){
            profit[msg.sender] += msg.value / 20;
        }

        profit[msg.sender] += msg.value / 20;

        withdrawals[msg.sender] = (profit[msg.sender]*2 - withdrawals[msg.sender]) / 40;

    }
}

