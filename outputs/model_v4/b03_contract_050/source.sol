pragma solidity ^0.4.11;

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
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            GoalReached(amountRaised);
        }
        crowdsaleClosed = true;
    }
    function issue(address receiver, uint amount) {
        totalSupply += amount;
        balanceOf[receiver] += amount;
        Transfer(this, receiver, amount);
    }
    function transfer(address _to, uint256 _value) {

        require(balanceOf[msg.sender] >= _value);
        require(balanceOf[_to] + _value > balanceOf[_to]);

        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);

    }
    function safeWithdrawal() afterDeadline {
        if (!crowdsaleClosed && balance[msg.sender] > 0) {
            uint amount = balance[msg.sender];
            msg.sender.transfer(amount);
            FundTransfer(msg.sender, amount, false);
            balance[msg.sender] = 0;
        }

        if (crowdsaleClosed || beneficiary == msg.sender) {
            beneficiary.transfer(amountRaised);
            FundTransfer(beneficiary, amountRaised, false);
        }
    }
    function () payable {
        require(!crowdsaleClosed);
        uint amount = msg.value;
        balance[msg.sender] += amount;
        amountRaised += amount;
        uint tokenAmount = amount / price * 10 ** decimals;
        totalSupply += tokenAmount;
        balanceOf[msg.sender] += tokenAmount;
        FundTransfer(msg.sender, amount, true);
    }
}
