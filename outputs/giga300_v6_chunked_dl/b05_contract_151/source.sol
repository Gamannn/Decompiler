pragma solidity ^0.4.24;

contract Invest {
    mapping (address => uint256) private investments;
    mapping (address => uint256) private withdrawalTime;
    mapping (address => uint256) private withdrawals;
    mapping (address => uint256) private profit;

    function investorInfo(address _investor) public view returns(uint256 investment, uint256 profit, uint256 withdrawal, uint256 withdrawable, uint256 lastWithdrawalBlock) {
        investment = investments[_investor];
        lastWithdrawalBlock = withdrawalTime[_investor];
        withdrawal = withdrawals[_investor];
        if ((5920 - (block.number - lastWithdrawalBlock) / 100) >= 0){
            withdrawable = profit[_investor];
        } else {
            withdrawable = 0;
        }
    }
}

