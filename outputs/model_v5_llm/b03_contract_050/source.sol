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
    mapping(address => uint256) public balance;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterDeadline() { if (now >= deadline) _; }

    function checkGoalReached() public afterDeadline {
        if (amountRaised >= fundingGoal){
            fundingGoalReached = true;
            FundTransfer(beneficiary, amountRaised, false);
        }
        crowdsaleClosed = true;
    }
    function issue(address target, uint256 mintedAmount) public {
        totalSupply += mintedAmount;
        balanceOf[target] += mintedAmount;
        Transfer(this, target, mintedAmount);
    }
    function transfer(address _to, uint256 _value) public {
        balanceOf[msg.sender] -= _value;
        balanceOf[_to] += _value;
        Transfer(msg.sender, _to, _value);
    }
    function safeWithdrawal() public afterDeadline {
        if (!fundingGoalReached && balance[msg.sender] > 0) {
            uint amount = balance[msg.sender];
            msg.sender.transfer(amount);
            FundTransfer(msg.sender, amount, false);
            balance[msg.sender] = 0;
        }

        if (fundingGoalReached || beneficiary == msg.sender) {

            beneficiary.transfer(amountRaised);
            FundTransfer(beneficiary, amountRaised, false);
        }
    }
    function () payable public {
        require(!crowdsaleClosed);
        address asender = msg.sender;
        uint amount = msg.value;
        balance[asender] += amount;
        amountRaised += amount;
        uint tokenAmount = ((amount / price) * (uint256(10) ** decimals));
        totalSupply += tokenAmount;
        balanceOf[asender] += tokenAmount;
        Transfer(this, asender, tokenAmount);
        FundTransfer(asender, amount, true);
    }
}
