pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    address public beneficiary;
    uint public fundingGoal;
    uint public amountRaised;
    uint public deadline;
    uint public priceT1;
    uint public priceT2;
    uint public priceT3;
    uint public priceT4;
    uint public startDate;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool fundingGoalReached = false;
    bool crowdsaleClosed = false;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterStart() {
        require(now >= startDate);
        _;
    }
    modifier afterDeadline() {
        require(now >= deadline);
        _;
    }
    modifier beforeDeadline() {
        require(now < deadline && now > startDate);
        _;
    }
    modifier afterDeadlineAndNotClosed() {
        require(now >= deadline && !crowdsaleClosed);
        _;
    }
    modifier afterDeadlineAndClosed() {
        require(now >= deadline && crowdsaleClosed);
        _;
    }

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function safeWithdrawal() afterDeadlineAndNotClosed() public {
        uint amount = balanceOf[msg.sender];
        balanceOf[msg.sender] = 0;
        if (amount > 0) {
            if (msg.sender.send(amount)) {
                FundTransfer(msg.sender, amount, false);
            } else {
                balanceOf[msg.sender] = amount;
            }
        }
    }
    function () payable afterDeadlineAndNotClosed {
        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;
        uint rate = priceT1;
        if(startDate + 7 days <= now){
            rate = priceT2;
        } else if(startDate + 14 days <= now){
            rate = priceT3;
        } else if(startDate + 21 days <= now){
            rate = priceT4;
        }

        tokenReward.transfer(msg.sender, amount / rate * 1 ether);
        FundTransfer(msg.sender, amount, true);
    }
}

