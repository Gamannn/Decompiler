pragma solidity ^0.4.11;

contract token {

    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);

}

contract Crowdsale {
    address public owner;
    bool public halted = false;
    string public name = "Crowdsale";
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        if (!halted) _;
    }
    modifier onlyInEmergency {
        if (halted) _;
    }
    modifier afterStarttime() { if (now >= startTime) _; }
    modifier beforeDeadline() { if (now < startTime + duration * 1 days) _; }

    function finalizeSale() external onlyOwner {
        require(!crowdsaleClosed);
        crowdsaleClosed = true;
        GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function withdrawal(uint amount) onlyOwner {
        beneficiary.transfer(amount);
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function changeBeneficiary(address newBeneficiary) onlyOwner {
        if (newBeneficiary != address(0)) {
            beneficiary = newBeneficiary;
        }
    }
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

