pragma solidity ^0.4.18;

contract CrowdsaleToken {
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    address public beneficiary;
    uint256 public fundingGoal;
    uint256 public amountRaised;
    uint public deadline;
    uint public price;
    bool public fundingGoalReached = false;
    bool public crowdsaleClosed = false;
    mapping (address => uint256) public balance;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {
        if(amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function issue(address target, uint256 mintedAmount) {
        totalSupply += mintedAmount;
        balanceOf[target] += mintedAmount;
        Transfer(this, target, mintedAmount);
    }
    function transfer(address _to, uint256 _value) public {
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal() afterDeadline {
        if (!fundingGoalReached) {
            uint amount = balance[msg.sender];
            if (amount > 0) {
                if (!msg.sender.send(amount)) throw;
                FundTransfer(msg.sender, amount, false);
                balance[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (beneficiary.send(amountRaised)) {
                FundTransfer(beneficiary, amountRaised, false);
            } else {
                throw;
            }
        }
    }
    function () payable external {
        require(!crowdsaleClosed);
        balance[msg.sender] += msg.value;
        amountRaised += msg.value;
        uint tokenAmount;
        if (fundingGoalReached == false){
            tokenAmount = msg.value / fundingGoal * 10 ** uint(decimals);
        } else {
            tokenAmount = msg.value / fundingGoal * 10 ** uint(decimals);
        }

        totalSupply += tokenAmount;
        balanceOf[msg.sender] += tokenAmount;
        emit Transfer(this, msg.sender, tokenAmount);
        emit FundTransfer(msg.sender, msg.value, true);
    }
}
