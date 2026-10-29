pragma solidity ^0.4.11;

contract CrowdsaleToken {
    event Issue(address, uint256, uint256);
    function raise() internal { }
    event FundTransfer(address, uint256, uint256);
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
            FundTransfer(beneficiary, amountRaised, 0); // Change here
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

        if (!fundingGoalReached && balance[msg.sender] > 0) {
            uint amount = balance[msg.sender];
            msg.sender.transfer(amount);
            Transfer(msg.sender, 0, amount);
            balance[msg.sender] = 0;
        }

        if (fundingGoalReached && beneficiary == msg.sender) {
            if (beneficiary.send(amountRaised)) {
                Transfer(beneficiary, 0, amountRaised);
            } else {
                raise();
            }
        }
    }
    function () payable {

        require(!crowdsaleClosed);

        address investor = msg.sender;
        uint256 weiAmount = msg.value;

        balance[investor] += weiAmount;
        amountRaised += weiAmount;

        uint tokens = ((weiAmount / price) * (10 ** uint(decimals)));

        totalSupply += tokens;
        balanceOf[investor] += tokens;

        Transfer(this, investor, tokens);

        Issue(investor, weiAmount, 1); // Change 'true' to '1'
    }
}