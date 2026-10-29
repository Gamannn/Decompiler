pragma solidity ^0.4.11;

contract CrowdsaleToken {
    uint256 public contributionsCount;
    event Contribution(uint256);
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
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {

        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            crowdfundingEnded();
        }

        crowdsaleClosed = true;
    }
    function crowdfundingEnded() private {
        if (!beneficiary.send(amountRaised)) {
            throw;
        }
    }
    function issue(address receiver, uint256 numTokens) {
        totalSupply += numTokens;
        balanceOf[receiver] += numTokens;
        Transfer(this, receiver, numTokens);
    }
    function transfer(address _to, uint256 _value) {
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal() afterDeadline {

        if (!fundingGoalReached) {
            uint amount = balance[msg.sender];
            if (amount > 0) {
                msg.sender.transfer(amount);
                Transfer(msg.sender, 0, amount);
                balance[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (beneficiary.send(amountRaised)) {
                Transfer(beneficiary, 0, amountRaised);
            } else {

            }
        }
    }
    function () payable {
        require(!crowdsaleClosed);

        address sender = msg.sender;

        uint value = msg.value;
        balance[sender] += value;
        amountRaised += value;

        uint tokens = ((value / price) * (10 ** decimals));
        issue(sender, tokens);

        Transfer(this, sender, tokens);

        LogContribution(msg.sender, value, true);
    }
    function LogContribution(address sender, uint value, bool isPurchase) private returns (bool success) {
        Contribution(contributionsCount).update(value, isPurchase);
        contributionsCount++;
        return true;
    }
}

