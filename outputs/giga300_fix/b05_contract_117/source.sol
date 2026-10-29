pragma solidity ^0.4.18;

interface token {

    function transferFrom(address _from, address _to, uint256 _value) external returns (bool success);
}

contract Crowdsale {
    address public beneficiary;
    uint public fundingGoal;
    uint public amountRaised;
    uint public deadline;
    uint public priceT1;
    uint public priceT2;
    uint public priceT3;
    uint public priceT4;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool fundingGoalReached = false;
    bool crowdsaleClosed = false;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterStart(){
        require(now >= startDate());
        _;
    }
    modifier afterDeadline(){
        require(now > deadline);
        _;
    }
    modifier beforeDeadline(){
        require(now <= deadline);
        _;
    }
    modifier afterCrowdsaleClose(){
        require(crowdsaleClosed);
        _;
    }
    modifier beforeCrowdsaleClose(){
        require(!crowdsaleClosed);
        _;
    }

    function checkGoalReached() public afterDeadline{
        if(amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
    }
    function startDate() public constant returns(uint){
        return priceT1;
    }
    function safeWithdrawal() public afterDeadline{
        if (!fundingGoalReached){
            uint amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0){
                if (msg.sender.send(amount)){
                    emit FundTransfer(msg.sender, amount, false);
                } else {
                    balanceOf[msg.sender] = amount;
                }
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender){
            if (beneficiary.send(amountRaised)){
                emit FundTransfer(beneficiary, amountRaised, false);
            } else {

                fundingGoalReached = false;
            }
        }
    }
    function () payable public afterCrowdsaleClose{
        uint amount = msg.value;
        balanceOf[msg.sender] += amount;
        amountRaised += amount;
        if (now <= deadline + 1 weeks){
            priceT1 = priceT1;
        } else if (now <= deadline + 2 weeks){
            priceT1 = priceT2;
        }else if (now <= deadline + 3 weeks){
            priceT1 = priceT3;
        }else if (now <= deadline + 4 weeks){
            priceT1 = priceT4;
        }

        tokenReward.transferFrom(beneficiary, msg.sender, amount / priceT1 * 1 ether);

        emit FundTransfer(msg.sender, amount, true);
    }
}

