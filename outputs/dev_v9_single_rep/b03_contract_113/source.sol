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

  function totalSupply() constant returns (uint256 supply) {}

  function balanceOf(address _owner) constant returns (uint256 balance) {}

  function transfer(address _to, uint256 _value) returns (bool success) {}

  function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {}

  function approve(address _spender, uint256 _value) returns (bool success) {}

  function allowance(address _owner, address _spender) constant returns (uint256 remaining) {}

  event Transfer(address indexed _from, address indexed _to, uint256 _value);
  event Approval(address indexed _owner, address indexed _spender, uint256 _value);

  uint public decimals;
  string public name;
}

contract Crowdsale {
    using SafeMath for uint;
    address public owner;
    bool public halted;
    string public name = 'TokenCrowdsale';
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
    modifier afterDeadline() { if (now >= deadline()) _; }
    modifier beforeDeadline() { if (now < deadline()) _; }
    modifier afterStartTime() { if (now >= startTime) _; }
    modifier beforeEndTime() { if (now < endTime()) _; }
    modifier saleIsOn() { require(!crowdsaleClosed); _; }
    modifier saleIsNotOn() { require(crowdsaleClosed); _; }

    function deadline() constant returns (uint256) {
        return startTime + duration;
    }
    function endTime() constant returns (uint256) {
        return startTime + duration*2;
    }
    function finalizeSale () onlyOwner saleIsNotOn {
      crowdsaleClosed = true;
      GoalReached(amountRaised);
    }
    function halt() external onlyOwner {
      halted = true;
    }
    function withdrawal (uint _amount) onlyOwner {
        beneficiary.transfer(_amount);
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

