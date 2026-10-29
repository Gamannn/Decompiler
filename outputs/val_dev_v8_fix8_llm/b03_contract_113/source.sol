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

contract Token is owned, safeMath {
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success);
    function approveAndCall(address _spender, uint256 _value, bytes _extraData) returns (bool success);
    function allowance(address _owner, address _spender) constant returns (uint256 remaining);
    function balanceOf(address _owner) constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) returns (bool success);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Crowdsale {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name = 'Crowdsale';
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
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

    function finalizeSale () onlyOwner afterDeadline {
        crowdsaleClosed = true;
        GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
        halted = true;
    }
    function withdrawal(uint _amount) onlyOwner {
        if(!beneficiary.send(_amount)) throw;
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function changeBeneficiary(address newBeneficiary) onlyOwner {
        if(newBeneficiary != address(0)) {
            beneficiary = newBeneficiary;
        }
    }
    function transferOwnership(address newOwner) onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

