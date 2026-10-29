pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount) external;
}

contract TMONEYsale {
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
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() public afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            emit GoalReached(beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function safeWithdrawal() public afterDeadline {
        if (!fundingGoalReached) {
            uint amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0) {
                if (msg.sender.send(amount)) {
                   emit FundTransfer(msg.sender, amount, false);
                } else {
                    balanceOf[msg.sender] = amount;
                }
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (beneficiary.send(amountRaised)) {
               emit FundTransfer(beneficiary, amountRaised, false);
            } else {

                fundingGoalReached = false;
            }
        }
    }
    function () payable public {
        require(!crowdsaleClosed);
        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;

        uint price = priceT1;
        if (startDate + 7 days <= now)
            price = priceT4;
        else if (startDate + 14 days <= now)
            price = priceT3;
        else if (startDate + 90 days <= now)
            price = priceT2;

        tokenReward.transfer(msg.sender, amount / price * 1 ether);
       emit FundTransfer(msg.sender, amount, true);

    }
}

