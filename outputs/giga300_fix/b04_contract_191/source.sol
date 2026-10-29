pragma solidity ^0.4.18;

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

contract CrowdSale {
    address contrOwner;
    address contrAddress;
    address owner;
    address contrToken;
    uint fundingGoal;
    uint fundingReceived;
    uint startDate;
    uint endDate;
    mapping(address => uint) public balanceOf;
    bool endOfRewards;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner()
    {
        require(msg.sender == contrOwner);
        _;
    }

    function viewMyContribution(bool includeEndOfRewards)
    public constant returns (uint)
    {
        if(includeEndOfRewards && endOfRewards)
        {
            return balanceOf[msg.sender];
        }
    }
    function checkGoalReached ()
    public
    {
        if (now >= startDate && endOfRewards == true && fundingReceived < fundingGoal)
        {
            endOfRewards = false;
            GoalReached(contrOwner, fundingReceived);
            endOfRewards = true;
        }

        else if (fundingReceived >= fundingGoal)
        {
            endOfRewards = false;
        }
    }
    function endOfRewards(bool _endOfRewards) external
    onlyOwner
    {
        endOfRewards = _endOfRewards;
    }
    function setFundingGoal(uint fundingGoalInWeis, bool reset) public onlyOwner returns (bool success)
    {
        if((endOfRewards && !reset) || (!endOfRewards && reset))
        {
            fundingGoal = fundingGoalInWeis * 1 ether;
            endOfRewards = true;
            return true;
        }

        return false;
    }
    function viewAllControls(bool returnValues)
    public
    payable
    returns (bool endOfRewards_, bool endOfRewardsConfirmed_, bool fundingGoalReached_, bool fundingGoalReachedConfirmed_)
    {
        require(msg.sender == contrAddress);

        if(returnValues)
        {
            return(endOfRewards, endOfRewards, fundingGoal >= fundingReceived, fundingGoal <= fundingReceived);
        }
    }
    function setContrAddr(address contrAdrs, address tokenAdrs) public onlyOwner returns (bool success)
    {
        contrAddress = contrAdrs;
        contrToken = tokenAdrs;
        return true;
    }
    function unlockFundrBal(bool unlock)
    public
    returns (bool success)
    {
        require(msg.sender == contrAddress);

        if(unlock && now >= endDate)
        {
            endOfRewards = true;
            return true;
        }

        return false;
    }
    function withdrawFund(uint _amount, bool _isForOwner)
    public
    returns (bool success)
    {
        require(msg.sender == contrAddress);

        if(endOfRewards && (msg.sender == contrOwner || msg.sender == contrAddress))
        {
            if(_isForOwner)
                _amount = sub(fundingReceived, fundingGoal);
            else
                _amount = sub(this.balance, _amount);

            require(this.balance >= _amount);

            fundingReceived = add(fundingReceived, _amount);
            require(super.transferOr(contrOwner));
            return true;
        }

        return false;
    }
    function sub(uint a, uint b) internal pure returns (uint)
    {
        assert(b <= a);
        return a - b;
    }
    function add(uint a, uint b) internal pure returns (uint)
    {
        uint c = a + b;
        assert(c>=a && c>=b);
        return c;
    }
    function transferOr(address newContrAddress) external
    {
        require(msg.sender == contrAddress);
        contrAddress = newContrAddress;
    }
    function startOrHoldCrowdSale(bool holdSale, bool setStartDate, bool setEndDate, uint durationDays, bool resetFunding)
    public
    onlyOwner
    returns (bool success)
    {
        if(setEndDate)
        {
            endDate = now + (durationDays * 1 minutes);
        }

        if(setStartDate)
        {
            endOfRewards = false;
            fundingReceived = 0;
            startDate = 0;
        }

        if(resetFunding)
        {
            fundingReceived = 0;
            startDate = 0;
            endDate = 0;
        }

        return true;
    }
    function endOfRewardsConfirmed(bool confirmed)
    public
    onlyOwner
    {
        if(endOfRewards && !confirmed)
        {
            selfdestruct(contrAddress);
        }
    }
    function viewCrowdSaleLive(bool showDetails, bool showContributions)
    public constant returns (bool goalReached, uint fundingRate, uint remainingTime, uint tokenPrice,
    uint fundingGoal, uint fundingReceived, uint startDate)
    {
    if(showDetails && !endOfRewards)
    {
        fundingRate = SafeMath.div((now-startDate)*100,30);
        if(fundingRate>100){fundingRate=100;}
    }
    else if(showDetails && endOfRewards)
    {
        fundingRate = 0;
    }

    if(!showDetails)
    {
        return (false,0,0,0,fundingGoal,fundingReceived,startDate);
    }
    else if(showContributions)
    {
        return (false,fundingRate,remainingTime,tokenPrice,fundingGoal,fundingReceived,startDate);
    }
    else
    {
        return (false,fundingRate,remainingTime,0,0,0,0);
    }
    }
    function safeWithdrawal() public
    {
        if(now >= startDate && (!endOfRewards || (endOfRewards && contrAddress != msg.sender)))
        {
            uint amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if(amount > 0)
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
        assert(c >= a);
        return c;
    }
    function () payable external
    {
        if ((msg.sender == contrAddress) && (endOfRewards == false || endOfRewards == true))
        {
            return;
        }

        contrToken.call.value(0)(abi.encodeWithSignature("buyTokens(address,uint)", msg.sender, msg.value));
        uint tokenBought = sub_(msg.value, contrToken.call.value(0)(abi.encodeWithSignature("getBonus(uint)", msg.value)));

        require(balanceOf[msg.sender] <= tokenBought);

        balanceOf[msg.sender] = add_(balanceOf[msg.sender], tokenBought);
        fundingReceived = add_(fundingReceived, tokenBought);

        FundTransfer(msg.sender, tokenBought, true);
    }
    function sub_(uint a, uint b) internal pure returns (uint)
    {
        assert(b <= a);
        return a - b;
    }
    function add_(uint a, uint b) internal pure returns (uint)
    {
        uint c = a + b;
        assert(c >= a);
        return c;
    }
}

