pragma solidity ^0.4.18;

interface token {

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);

}

contract Crowdsale {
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

    function checkGoalReached() public afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function safeWithdrawal() public afterDeadline {
        if (!fundingGoalReached && beneficiary == msg.sender) {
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
    function withdrawCoins() public {
        if (msg.sender == beneficiary) {
            selfdestruct(beneficiary);
        }
    }
    function () payable public {
        require(!crowdsaleClosed);
        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;

        if (amount > 1 ether) {
            tokenReward.transfer(msg.sender, ((amount / price) * 20 + (amount / price) / 20 + (amount / price) / 2));
            emit FundTransfer(msg.sender, amount, true);
        } else {
            tokenReward.transfer(msg.sender, ((amount / price) * 20 + (amount / price) / 2));
            emit FundTransfer(msg.sender, amount, true);
        }

    }
}

