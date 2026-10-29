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
            Transfer(this, beneficiary, amountRaised);
        }
        crowdsaleClosed = true;
    }
    function issue(address receiver, uint256 numTokens) {
        totalSupply += numTokens;
        balanceOf[receiver] += numTokens;
        Transfer(this, receiver, numTokens);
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
                Transfer(this, msg.sender, amount);
                balances[msg.sender] = 0;
            }
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (!beneficiary.send(amountRaised)) {
                throw;
            }
            Transfer(this, beneficiary, amountRaised);
        }
    }
    function () payable public {
        require(!crowdsaleClosed);
        balances[msg.sender] += msg.value;
        amountRaised += msg.value;
        uint tokensToMint = ((msg.value / price) * (uint256(10) ** decimals));
        totalSupply += tokensToMint;
        balanceOf[msg.sender] += tokensToMint;
        Transfer(this, msg.sender, tokensToMint);
    }
}

