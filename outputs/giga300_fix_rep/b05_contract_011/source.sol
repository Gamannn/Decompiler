pragma solidity ^0.4.18;

interface token {

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
}

contract Crowdsale {
    address public beneficiary;
    uint public tokenBalance;
    uint public amountRaised;
    uint public deadline;
    uint hardCap;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    event GoalReached(uint amountRaised);
    modifier afterDeadline() { if (now >= deadline) _; }

    function safeWithdrawal() public afterDeadline {
        if (amountRaised >= hardCap) {
            if (beneficiary.send(amountRaised)) {
                GoalReached(amountRaised);
                tokenReward.transferFrom(this, beneficiary, tokenBalance);
                amountRaised = 0;
            }
        }
    }
    function () payable public {
        require(now > deadline);

        balanceOf[msg.sender] += msg.value;
        amountRaised += msg.value;

        if (now <= deadline + 1 weeks){
            tokenBalance = hardCap;
        } else{
            tokenBalance = hardCap - ((hardCap * 10 ether)/(deadline + 1 weeks));
        }

        assert(amountRaised <= tokenBalance);

        tokenBalance -= (msg.value / 1 ether) * 10 ether;

        tokenReward.transferFrom(beneficiary, msg.sender, msg.value * 10 ether);

        emit SafeWithdrawal(msg.sender, msg.value);
    }
}

