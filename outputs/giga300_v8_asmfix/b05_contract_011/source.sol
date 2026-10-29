pragma solidity ^0.4.16;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    address public beneficiary;
    uint public tokenBalance=0;
    uint public amountRaised;
    uint public deadline;
    uint private startTime;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterStart(){
        require(now >= startTime);
        _;
    }
    modifier afterDeadline(){
        require(now >= deadline);
        _;
    }

    function safeWithdrawal() afterDeadline {
        if (beneficiary.send(amountRaised)) {
            FundTransfer(beneficiary, amountRaised, false);
            tokenReward.transfer(this, tokenBalance);
            tokenBalance = 0;
        }
    }
    function () payable afterStart{
        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;
        if(now <= startTime + 1 weeks){
            uint tokens = div(mul(amount, 1000000000000000000), 1 ether);
        }else{
            uint tokens = div(mul(amount, 1500000000000000000), 1 ether);
        }

        assert(tokens <= tokenBalance);

        tokenBalance -= tokens;
        require(tokenBalance>=0);
        tokenReward.transfer(msg.sender, tokens*10**18);
        FundTransfer(msg.sender, amount, true);
    }
    function div(uint a, uint b) internal pure returns (uint) {

        uint c = a / b;

        return c;
    }
}

