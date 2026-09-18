pragma solidity ^0.4.18;

contract CrowdsaleToken {
    string public standard;
    string public name;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping (address => uint256) public balanceOf;
    address public beneficiary;
    uint256 public fundingGoal;
    uint256 public amountRaised;
    uint256 public deadline;
    uint256 public price;
    bool public fundingGoalReached = false;
    bool public crowdsaleClosed = false;
    mapping (address => uint256) public balance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            emit GoalReached(beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function issue(address receiver, uint256 amount) {
        totalSupply += amount;
        balanceOf[receiver] += amount;
        Transfer(this, receiver, amount);
    }
    function symbol() public constant returns (string symbol) { symbol; }
    function transfer(address _to, uint256 _value) {
        balance[msg.sender] -= _value;
        balance[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal() afterDeadline {
        if (!fundingGoalReached) {
            uint256 amount = balance[msg.sender];
            if (amount > 0) {
                if (!msg.sender.send(amount)) throw;
                Transfer(msg.sender, 0, amount);
                balance[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (!beneficiary.send(amountRaised - fundingGoal)) throw;
            Transfer(beneficiary, 0, amountRaised - fundingGoal);
        }
    }
    function () payable external {
        require(!crowdsaleClosed);

        uint amount = msg.value;
        balance[msg.sender] += amount;
        amountRaised += amount;

        uint tokenAmount = amount / price * 10 ** uint(decimals);
        totalSupply += tokenAmount;
        balanceOf[msg.sender] += tokenAmount;

        Transfer(this, msg.sender, tokenAmount);

        Issue(msg.sender, amount);
    }
}
