pragma solidity ^0.4.18;

contract Crowdsale {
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
    mapping (address => uint256) balances;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            Transfer(beneficiary, amountRaised);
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
    function balance(address _owner) constant returns (uint256 balance) {
        return balances[_owner];
    }
    function safeWithdrawal() public afterDeadline {
        if (!fundingGoalReached) {
            uint amount = balances[msg.sender];
            if (amount > 0) {
                msg.sender.transfer(amount);
                Transfer(msg.sender, 0, amount);
                balances[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            beneficiary.transfer(amountRaised);
            Transfer(beneficiary, 0, amountRaised);
        }
    }
    function () payable {
        require(!crowdsaleClosed);
        uint amount = msg.value;
        balances[msg.sender] += amount;
        amountRaised += amount;
        uint tokens = amount / price * (uint(10) ** decimals);
        totalSupply += tokens;
        balanceOf[msg.sender] += tokens;
        Transfer(this, msg.sender, tokens);
        Issue(msg.sender, amount, 1);
    }
}

