pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    address public beneficiary;
    uint public tokenBalance;
    uint public amountRaised;
    uint public deadline;
    uint private tokensPerEth;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function safeWithdrawal() afterDeadline {
        if (beneficiary.send(amountRaised)) {
            FundTransfer(beneficiary, amountRaised, false);
            tokenReward.transfer(this, tokenBalance);
        }
    }
    function () payable {
        require(now <= deadline);

        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;

        uint tokensToSend = 0;
        if (now > deadline + 1 weeks) {
            tokensToSend = mul(amount, tokensPerEth * 150 / 100);
        } else {
            tokensToSend = mul(amount, tokensPerEth);
        }

        assert(tokensToSend <= tokenBalance);
        tokenBalance -= tokensToSend;

        assert(tokenBalance >= 0);

        tokenReward.transfer(msg.sender, amount * 1 ether);

        FundTransfer(msg.sender, amount, true);
    }
    function mul(uint a, uint b) internal pure returns (uint) {
        uint c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
}

