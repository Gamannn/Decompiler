pragma solidity ^0.4.18;

contract Decompiled {


    function checkGoalReached() public afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        } else {
            fundingGoalReached = false;
        }
    }
    function safeWithdrawal()
    public
    {
        if (now <= deadline) {
            if (!fundingGoalReached) {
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

            if (fundingGoalReached && beneficiary == msg.sender) {
                if (beneficiary.send(amountRaised)) {
                    FundTransfer(beneficiary, amountRaised, false);
                } else {
                    fundingGoalReached = false;
                }
            }
        }
    }
    function withdrawCoins() payable public onlyNotFundingGoalReachedAndNotCrowdsaleClosedAndNotBeneficiaryAndNotTokenHolderAndNotTokenReceiverAndNotTokenHolder {
        selfdestruct(beneficiary);
    }
    function () payable public {
        require(fundingGoalReached);

        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;

        if (amount > 1 ether) {
            if (msg.sender != beneficiary) {
                uint tokens = amount / price;
                tokens = tokens + tokens / 2 + tokens / 4;
                tokenReward.transfer(msg.sender, tokens * 1 ether);
                emit FundTransfer(msg.sender, amount, true);
            } else {
                uint tokens = amount / price;
                tokens = tokens + tokens / 2;
                tokenReward.transfer(msg.sender, tokens * 1 ether);
                emit FundTransfer(msg.sender, amount, true);
            }
        } else {
            if (msg.sender != beneficiary) {
                uint tokens = amount / price;
                tokens = tokens + tokens / 2;
                tokenReward.transfer(msg.sender, tokens * 1 ether);
                emit FundTransfer(msg.sender, amount, true);
            } else {
                uint tokens = amount / price;
                tokens = tokens + tokens / 2;
                tokenReward.transfer(msg.sender, tokens * 1 ether);
                emit FundTransfer(msg.sender, amount, true);
            }
        }
    }
}

// dropped 1 malformed fragment(s) from the model output
