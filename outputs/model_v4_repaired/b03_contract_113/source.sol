pragma solidity ^0.4.11;

contract token { function transferFrom(address sender, address receiver, uint amount){  } }

contract Crowdsale {
    address public owner;
    bool public halted;
    string public name;
    address public beneficiary;
    uint public startTime;
    uint public duration = 1 days * 7;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price = 10000000000000000;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner {
        require(msg.sender == owner); _;
    }
    modifier stopInEmergency { if (!halted) _; }
    modifier onlyInEmergency { if (halted) _; }
    modifier afterStart {
        require(now >= startTime); _;
    }
    modifier beforeEnd {
        require(now < startTime + duration); _;
    }
    modifier afterEnd {
        require(now >= startTime + duration); _;
    }

    function finalizeSale () onlyOwner afterEnd {
        crowdsaleClosed = true;
        GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function withdrawal(uint _amount) onlyOwner {
        beneficiary.transfer(_amount);
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function changeBeneficiary(address _beneficiary) onlyOwner {
        if (_beneficiary != address(0)) {
            beneficiary = _beneficiary;
        }
    }
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}
