pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    address public beneficiary;
    uint public softCap;
    uint public hardCap;
    uint public amountRaised;
    uint public deadline;
    uint public price;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool fundingOpen = true;
    bool crowdsaleClosed = false;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {

        if (amountRaised >= softCap) {
            fundingOpen = false;
            GoalReached(amountRaised);
        }

        crowdsaleClosed = true;
    }
    function safeWithdrawal() afterDeadline {
        if (!fundingOpen) {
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

        if (fundingOpen && beneficiary == msg.sender) {
            if (beneficiary.send(amountRaised)) {
                FundTransfer(beneficiary, amountRaised, false);
            } else {
                fundingOpen = false;
            }
        }
    }
    function () payable {
        require(!crowdsaleClosed);
        require(hardCap > amountRaised);

        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;

        tokenReward.transfer(msg.sender, amount * 10 ** price / hardCap);
        FundTransfer(msg.sender, amount, true);
    }
}

