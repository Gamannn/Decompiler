pragma solidity ^0.4.11;

library SafeMath {
    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function balanceOf(address _owner) constant returns (uint256 balance);
}

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name;
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require (!halted);
        _;
    }
    modifier onlyInEmergency {
        require (halted);
        _;
    }
    modifier afterStart() {
        require(now >= startTime);
        _;
    }
    modifier beforeDeadline() {
        require(now < startTime + duration);
        _;
    }
    modifier afterDeadline() {
        require(now >= startTime + duration);
        _;
    }

    function finalizeSale () onlyOwner external {
        require(!crowdsaleClosed);

        crowdsaleClosed = true;
        GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function withdrawal(uint value) onlyOwner {
        if(!beneficiary.send(value)) throw;
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function changeBeneficiary(address _newBeneficiary) onlyOwner {
        if (_newBeneficiary != address(0)) {
            beneficiary = _newBeneficiary;
        }
    }
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

