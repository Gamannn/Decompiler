pragma solidity ^0.4.18;

interface TokenInterface { function member() external; }

library SafeMath {

  function mul(uint256 a, uint256 b) internal pure returns (uint256) {
    if (a == 0) {
      return 0;
    }
    uint256 c = a * b;
    assert(c / a == b);
    return c;
  }

  function div(uint256 a, uint256 b) internal pure returns (uint256) {

    uint256 c = a / b;

    return c;
  }

  function sub(uint256 a, uint256 b) internal pure returns (uint256) {
    assert(b <= a);
    return a - b;
  }

  function add(uint256 a, uint256 b) internal pure returns (uint256) {
    uint256 c = a + b;
    assert(c >= a);
    return c;
  }
}

contract Token {

    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    function balanceOf(address tokenOwner) public constant returns (uint balance);
}

contract CrowdSale {
    uint256;
    uint256;
    address contrAdd;
    address owner;
    address contrAddress;
    address tokenAddress;
    uint fundingGoal;
    uint fundingReceived;
    uint startDate;
    uint endDate;
    mapping(address => uint256) public balanceOf;
    bool endOfReward;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function viewMyContribution(bool _view) public constant returns (uint myContribution)
    {
        if(_view==true && endOfReward==true)
        {
            return balanceOf[msg.sender];
        }
    }
    function checkGoalReached() public
    {
        if (now >= endDate && endOfReward == true)
        {
            if (fundingReceived >= fundingGoal)
            {
                endOfReward = false;
                GoalReached(contrAdd, fundingReceived);
                endOfReward = true;
            }
            else
            {
                endOfReward = false;
            }
        }
    }
    function endOfRewards(bool _endOfReward) external onlyOwner
    {
        endOfReward = _endOfReward;
    }
    function setFundingGoal(uint _fundingGoal, bool _endOfReward) public onlyOwner returns (bool success)
    {
        if(endOfReward == false || _endOfReward == true)
        {
            fundingGoal = _fundingGoal * 1 ether;
            endOfReward = true;
        }
        return true;
    }
    function viewAllControls(bool showControls) public onlyOwner returns (bool endOfReward_, bool endOfRewardConf_, bool endOfRewardConfirmed_, bool endOfRewardConfirmedByOwner_)
    {
        if(showControls == true)
        {
            return(endOfReward,endOfRewardConf,endOfRewardConfirmed,endOfRewardConfirmedByOwner_);
        }
    }
    function setContrAddr(address contrAdrs, address toknAdrs) public onlyOwner returns (bool success)
    {
        contrAddress = contrAdrs;
        tokenAddress = toknAdrs;
        return true;
    }
    function unlockFundrBal(bool _unlock) public onlyOwner returns (bool success)
    {
        if(now >= startDate)
        {
            endOfReward = _unlock;
            return true;
        }
    }
    function withdrawFund(uint value, bool isFinal) public onlyOwner returns (bool success)
    {
        if(endOfReward && msg.sender==contrAdd && endOfReward==false)
        {
            uint finalValue=0;
            if(isFinal==true)
                finalValue=SafeMath.sub(fundingReceived,fundingGoal);

            require(this.balance>=finalValue);
            fundingReceived=SafeMath.add(fundingReceived,finalValue);
            success=withdrawTo(contrAdd,finalValue);
            require(success==true);
        }
        else
        {
            return false;
        }
    }
    function withdrawTo(address beneficiary, uint weiAmount) internal returns (bool)
    {
        beneficiary.transfer(weiAmount);
        FundTransfer(beneficiary, weiAmount, false);
        return true;
    }
    function transferOr(address newOwner) external onlyOwner
    {
        owner = newOwner;
    }
    function startOrHoldCrowdSale(bool startNow, bool holdIt, bool endIt, uint durationInDays, bool resetFunds) public onlyOwner returns (bool success)
    {
        if(startNow)
        {
            startDate = now + durationInDays * 1 minutes;
        }

        if(holdIt)
        {
            endOfReward = true;
            fundingReceived = 0;
            fundingGoal = 0;
        }

        if(endIt)
        {
            fundingReceived = 0;
            startDate = 0;
        }

        return true;
    }
    function endOfRewardsConfirmed(bool confirmed)
    public
    onlyOwner
    {
        if(endOfReward==true && confirmed==true)
        {
            selfdestruct(owner);
        }
    }
    function viewCrowdSaleLive(bool liveOnly, bool showDetails) public view returns (uint256 remainingTime, uint256 currentRate, uint256 fundingGoalInWei, uint256 fundingReceivedInWei, uint256 fundingLeftInWei, uint256 fundingGoalInEth, uint256 fundingReceivedInEth)
    {
        if((liveOnly==true && endOfReward==false))
        {
            if(startDate < now)
            {
                remainingTime = sub(endDate,now)/60;
            }
        }

        Token token = Token(tokenAddress);
        currentRate = token.balanceOf(contrAddress);

        if(showDetails==true)
        {
            return (
                remainingTime,
                currentRate,
                fundingGoal,
                fundingReceived,
                sub(fundingGoal,fundingReceived),
                fundingGoal/10**18,
                fundingReceived/10**18
            );
        }
        else
        {
            if(liveOnly==false)
            {
                return (
                    remainingTime,
                    currentRate,
                    fundingGoal,
                    fundingReceived,
                    sub(fundingGoal,fundingReceived),
                    fundingGoal/10**18,
                    fundingReceived/10**18
                );
            }
        }
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256)
    {
        assert(b <= a);
        return a - b;
    }
    function safeWithdrawal() public
    {
        if ((now >= endDate) && (endOfReward==true || endOfReward==false) && msg.sender != owner)
        {

            uint amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0)
            {
                require(this.balance >= amount);
                msg.sender.transfer(amount);
                FundTransfer(msg.sender, amount, false);

                fundingReceived = safeAdd(fundingReceived, amount);
            }

        }
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c)
    {
        c = a + b;
        require(c >= a);
    }
    function () payable public
    {
        require((msg.sender == owner) && ((endOfReward==false) || (endOfReward==true)));
        contribute();
    }
    function contribute() internal
    {
        TokenInterface contr = TokenInterface(contrAddress);
        uint256 tokens = contr.mintTokens.value(msg.value)(msg.sender, this);

        require(tokens != 0);
        if(tokens > 0)
        {
            require(withdrawFrom(msg.sender, tokens));
        }

        uint256 remainingValue = msg.value.sub(tokens);
        balanceOf[msg.sender] = SafeMath.add(balanceOf[msg.sender], remainingValue);
        fundingReceived = SafeMath.add(fundingReceived, remainingValue);
        FundTransfer(msg.sender, remainingValue, true);
    }
    function withdrawFrom(address _backer, uint256 _amount) internal returns (bool)
    {
        require(_amount > 0);
        _backer.transfer(_amount);
        FundTransfer(_backer, _amount, false);
        return true;
    }
}

