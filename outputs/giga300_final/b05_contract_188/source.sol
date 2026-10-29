pragma solidity ^0.5.12;

contract Withdrawable {
    mapping(address => uint256) private balances;
    mapping(address => uint256) private lastWithdrawalTime;
    uint256 constant MIN_WITHDRAWAL_INTERVAL = 1 days;
    uint256 constant MAX_WITHDRAWAL_AMOUNT = 1 ether;

    function () external payable {
        balances[msg.sender] = block.number;
        balances[msg.sender] += msg.value;
    }
    function withdraw() external {
        require(msg.sender == tx.origin);
        if ((block.number - lastWithdrawalTime[msg.sender]) > MIN_WITHDRAWAL_INTERVAL) {
            uint256 amount = balances[msg.sender] * (block.number - lastWithdrawalTime[msg.sender]) / 100;
            if (amount > 0 && amount <= address(this).balance) {
                msg.sender.transfer(amount);
                balances[msg.sender] = 0;
            }
        }
    }
}

