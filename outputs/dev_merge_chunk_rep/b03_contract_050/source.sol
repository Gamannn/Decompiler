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
    uint256 public price;
    bool public fundingGoalReached = false;
    bool public crowdsaleClosed = false;
    mapping (address => uint256) public balance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {

        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            crowdsaleClosed = true;
            FundTransfer(beneficiary, amountRaised, false);
        }
        else {
            crowdsaleClosed = true;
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
                if (!msg.sender.send(amount)) {
                    throw;
                }
                Transfer(msg.sender, msg.sender, amount);
                balance[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (!beneficiary.send(amountRaised)) {
                throw;
            }
            Transfer(beneficiary, beneficiary, amountRaised);
        }
    }
    function () payable {
        require(!crowdsaleClosed);

        address sender = msg.sender;

        uint value = msg.value;
        balance[sender] += value;
        amountRaised += value;

        uint tokenAmount = ((value / price) * 1 ether);

        createTokens(sender, tokenAmount);

        Transfer(this, sender, tokenAmount);

        Issue(sender, value, true);
    }
    function createTokens(address receiver, uint amount) private {
        totalSupply += amount;
        balanceOf[receiver] += amount;
    }
}

