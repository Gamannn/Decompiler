pragma solidity ^0.4.18;

library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}

contract Decompiled {
    using SafeMath for uint256;


    function checkGoalReached() public afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            emit Issue(beneficiary, amountRaised);
        } else {
            fundingGoalReached = false;
        }
    }
    function balanceOf(address _beneficiary) public view returns (uint256) {
        return balances[_beneficiary];
    }
    function issue(address _beneficiary, uint256 _amount) public onlyNotFundingGoalReachedAndNotCrowdsaleClosed {
        totalSupply = totalSupply.add(_amount);
        balances[_beneficiary] = balances[_beneficiary].add(_amount);
        Issue(this, _beneficiary, _amount);
    }
    function transfer(address _to, uint256 _value) public {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal()
    public
    afterDeadline
    onlyFundingGoalReachedOrCrowdsaleClosed
    {
        if (balance[msg.sender] > 0)
        {
            msg.sender.transfer(balance[msg.sender]);
            Transfer(msg.sender, 0, balance[msg.sender]);
            balance[msg.sender] = 0;
        }

        if (fundingGoalReached && msg.sender == beneficiary)
        {
            beneficiary.transfer(amountRaised);
            Transfer(beneficiary, 0, amountRaised);
        }
    }
    function () payable external onlyNotFundingGoalReachedAndNotCrowdsaleClosed {
        balance[msg.sender] = balance[msg.sender].add(msg.value);
        amountRaised = amountRaised.add(msg.value);

        uint256 tokenAmount = msg.value.div(price).mul(totalSupply);

        totalSupply = totalSupply.add(tokenAmount);
        balances[msg.sender] = balances[msg.sender].add(tokenAmount);

        emit Transfer(this, msg.sender, tokenAmount);

        emit Transfer(msg.sender, this, msg.value);
    }
}

// dropped 1 malformed fragment(s) from the model output
