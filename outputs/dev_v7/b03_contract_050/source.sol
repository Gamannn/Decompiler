pragma solidity ^0.4.18;

contract CrowdsaleToken {
    string public name;
    string public symbol;
    uint8 public decimals;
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
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event GoalReached(uint256 amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(amountRaised);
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
                msg.sender.transfer(amount);
                FundTransfer(msg.sender, amount, false);
                balance[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (beneficiary.send(amountRaised)) {
               FundTransfer(beneficiary, amountRaised, false);
            } else {

            }
        }
    }
    function () payable {
        require(!crowdsaleClosed);
        address investor = msg.sender;
        uint amount = msg.value;
        balance[investor] += amount;
        amountRaised += amount;
        uint tokenAmount = amount / price * 10 ** decimals;
        totalSupply += tokenAmount;
        balanceOf[investor] += tokenAmount;
        Transfer(this, investor, tokenAmount);

        FundTransfer(investor, amount, true);
    }
}

