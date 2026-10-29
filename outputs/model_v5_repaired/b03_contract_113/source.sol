pragma solidity ^0.4.11;

contract StandardToken is owned, safeMath {
  function balanceOf(address who) constant returns (uint);
  function allowance(address owner, address spender) constant returns (uint);

  function transfer(address to, uint value) returns (bool ok);
  function approve(address spender, uint value) returns (bool ok);
  function transferFrom(address from, address to, uint value) returns (bool ok);
}

contract Crowdsale {
    address public owner;
    bool public halted;
    string public name = "Crowdsale";
    address public beneficiary;
    uint public startTime;
    uint public duration;
    uint public fundingGoal;
    uint public amountRaised;
    uint public price;
    StandardToken public tokenReward;
    mapping(address => uint256) public balanceOf;
    bool public crowdsaleClosed = false;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner {
      require(msg.sender == owner);
      _;
    }
    modifier stopInEmergency { if (!halted) _; }
    modifier onlyInEmergency { if (halted) _; }
    modifier onlyAfterStart {
        require(now >= startTime);
        _;
    }
    modifier onlyBeforeEnd {
        require(now < startTime + duration * 1 days);
        _;
    }
    modifier onlyAfterEnd {
        require(now >= startTime + duration * 1 days);
        _;
    }

    function finalizeSale() onlyOwner {
        require(crowdsaleClosed == false);
        crowdsaleClosed = true;
        GoalReached(beneficiary, amountRaised);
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
    function changeBeneficiary(address beneficiaryAddress) onlyOwner {
        if (beneficiaryAddress != address(0)) {
            beneficiary = beneficiaryAddress;
        }
    }
    function transferOwnership(address newOwner) onlyOwner {
      if (newOwner != address(0)) {
        owner = newOwner;
      }
    }
}
