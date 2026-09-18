pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function terminate()
    public
    onlyOwner
    {
        fundingGoalReached = false;
        tokenReward.terminate();
    }
    function ownerUnlockFund() external onlyFundingGoalOrFundingCapOrSaleClosedReached onlyBeneficiary {
        fundingCapReached = false;
    }
    function changeEndTime(uint256 newEndTime) onlyBeneficiary public {
        endTime = newEndTime;
    }
    function setRate(uint256 newRate) onlyOwner public {
        require(newRate >= 1 && newRate <= 100000);
        rate = newRate;
    }
    function unpause() external onlyOwner onlyNotSaleClosed {
        saleClosed = false;
        emit SaleClosed();
    }
    function paused() public view returns(bool) {
        return saleClosed;
    }
    function ownerSafeWithdrawal()
        onlyOwner
        onlyFundingGoalReached
    public {

        fundingGoalReached = false;
        fundingCapReached = true;
        saleClosed = true;
        if(beneficiary.send(this.balance)) {
            emit FundUnlocked(beneficiary, this.balance);
        } else {
            revert();
        }

        fundingGoalReached = true;
    }
    function pause() external onlyOwner onlyNotSaleClosed {
        saleClosed = true;
        emit SaleClosed();
    }
    function changeStartTime(uint256 newStartTime) onlyOwner public {
        startTime = newStartTime;
    }
    function owner() public view returns (address) {
        return owner;
    }
    function currentTime() public view returns (uint256) {
        return now;
    }
    function LOW_RANGE_RATE() public constant returns (uint256) {
        return 1;
    }
    function HIGH_RANGE_RATE() public constant returns (uint256) {
        return 1000000000000000000;
    }
    function safeWithdrawal()
    public
    onlyWhenFundingGoalOrFundingCapOrSaleClosedOrRefundAmountNotZeroAndBalanceOfNotZeroAndContributionsNotZero
    {
        require(refundAmount > 0);

        require(fundingGoalReached || fundingCapReached || saleClosed);

        fundingGoalReached = false;
        fundingCapReached = false;
        saleClosed = true;

        if (balanceOf[msg.sender] > 0 && contributions[msg.sender] > 0) {

            uint256 amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            msg.sender.transfer(amount);
            Refund(msg.sender, amount);
            refundAmount = refundAmount.add(amount);
        }

        fundingGoalReached = false;
        fundingCapReached = false;
        saleClosed = false;
    }
}

// dropped 3 malformed fragment(s) from the model output
