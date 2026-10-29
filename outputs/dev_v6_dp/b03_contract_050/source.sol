pragma solidity ^0.4.11;

contract CrowdsaleToken {
    event FundTransfer(address beneficiary, uint256 amountRaised);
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
    event Issue(address indexed _to, uint256 _value, bool _isPositive);

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            crowdsaleClosed = true;
            FundTransfer(beneficiary, amountRaised);
        }
        else {
            crowdsaleClosed = true;
        }
    }
    function issue(address target, uint256 mintedAmount) {

        totalSupply += mintedAmount;
        balanceOf[target] += mintedAmount;
        Transfer(this, target, mintedAmount);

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
                if (!msg.sender.send(amount)) throw;
                Transfer(msg.sender, 0, amount);
                balance[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (!beneficiary.send(amountRaised)) throw;
            Transfer(beneficiary, 0, amountRaised);
        }
    }
    function () payable{
        require(!crowdsaleClosed);
        address investor = msg.sender;
        uint amount = msg.value;
        balance[investor] += amount;
        amountRaised += amount;
        uint tokenAmount = ((amount / price) * (10 ** decimals));
        totalSupply += tokenAmount;
        balanceOf[investor] += tokenAmount;
        Transfer(this, investor, tokenAmount);

        Issue(investor, amount, true);
    }
}

