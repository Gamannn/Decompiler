pragma solidity ^0.4.11;

contract token { function transferFrom(address sender, address receiver, uint amount){  } }

contract CrowdsaleWatch {
    address public beneficiary;
    uint public fundingGoal;
    uint public amountRaised;
    uint public deadline;
    uint public price;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool fundingGoalReached = false;
    bool crowdsaleClosed = false;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function safeWithdrawal() afterDeadline {
        if (!crowdsaleClosed) {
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
    function withdrawCoins() afterDeadline {
        if(msg.sender == beneficiary){
            selfdestruct(beneficiary);
        }
    }
    function () payable{
        require(!crowdsaleClosed);
        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;

        if (amount > 10 ether) {

            tokenReward.transfer(msg.sender, amount / price * 20 / 100 + amount / price * 10 / 100 + amount / price * 5 / 100);

            FundTransfer(msg.sender, amount, true);
        } else {

            tokenReward.transfer(msg.sender, amount / price * 20 / 100 + amount / price * 10 / 100);

            FundTransfer(msg.sender, amount, true);
        }
    }
}
