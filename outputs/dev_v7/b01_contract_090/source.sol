pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Basic {
  function totalSupply() public view returns (uint256);
  function balanceOf(address who) public view returns (uint256);
  function transfer(address to, uint256 value) public returns (bool);
  event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
  function allowance(address owner, address spender) public view returns (uint256);
  function transferFrom(address from, address to, uint256 value) public returns (bool);
  function approve(address spender, uint256 value) public returns (bool);
  event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Crowdsale {
    using SafeMath for uint256;
    address public beneficiary;
    uint256 public fundingGoal;
    uint256 public fundingCap;
    uint256 public minContribution;
    bool public fundingGoalReached = false;
    bool public fundingCapReached = false;
    bool public saleClosed = false;
    uint256 public startTime;
    uint256 public endTime;
    ERC20 public tokenReward;
    uint256 public amountRaised;
    uint256 public refundAmount;
    uint256 public rate;
    bool public paused = false;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public contributions;
    event GoalReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier afterStart() {
      require(now >= startTime);
      _;
    }
    modifier beforeEnd() {
      require(now < endTime);
      _;
    }
    modifier afterEnd() {
      require(now > endTime);
      _;
    }
    modifier whenNotPaused() {
      require(!paused);
      _;
    }
    modifier whenPaused() {
      require(paused);
      _;
    }

    function () payable public {
      require(!saleClosed);
      require(refundAmount < fundingGoal);
      require(!fundingGoalReached);
      require(!fundingCapReached);

      saleClosed = true;

      uint amount = msg.value;
      require(amount >= minContribution);

      balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);
      amountRaised = amountRaised.add(amount);
      uint tokens = amount.mul(rate);
      require(tokenReward.transfer(msg.sender, tokens));

      if (tokenReward.transfer(msg.sender, tokens)) {
        emit FundTransfer(msg.sender, amount, true);
        contributions[msg.sender] = contributions[msg.sender].add(amount);
        checkFundingGoal();
        checkFundingCap();
      } else {
        revert();
      }
    }
    function checkFundingGoal() internal {
      if (!fundingGoalReached && amountRaised >= fundingGoal) {
        fundingGoalReached = true;
        emit GoalReached(beneficiary, amountRaised);
      }
    }
    function checkFundingCap() internal {
      if (!fundingCapReached && amountRaised >= fundingCap) {
        fundingCapReached = true;
        emit FundTransfer(beneficiary, amountRaised.sub(fundingGoal), false);
      }
    }
    function terminate() external {
      require(msg.sender == beneficiary);

      fundingGoalReached = true;
      tokenReward.transferOwnership(beneficiary);
    }
    function ownerUnlockFund() external afterEnd {
      require(msg.sender == beneficiary);

      fundingGoalReached = false;
    }
    function ownerAllocateTokens(address target, uint256 tokenAmount, uint256 bonusPercent) external {
      require(msg.sender == beneficiary);

      require(!saleClosed);

      saleClosed = true;

      require(tokenReward.allocateTokens(target, tokenAmount));

      balanceOf[target] = balanceOf[target].add(tokenAmount);
      amountRaised = amountRaised.add(tokenAmount);

      emit FundTransfer(target, tokenAmount, true);

      checkFundingGoal();
      checkFundingCap();

      saleClosed = false;
    }
    function changeEndTime(uint256 newTime) public {
      require(msg.sender == beneficiary);
      endTime = newTime;
    }
    function setRate(uint256 newRate) external {
      require(msg.sender == beneficiary);

      require(newRate >= 1 && newRate <= 1000000);

      rate = newRate;
    }
    function unpause() public {
      require(msg.sender == beneficiary);
      require(paused);

      paused = false;
      Unpause();
    }
    function ownerSafeWithdrawal() external {
      require(msg.sender == beneficiary);

      require(!saleClosed);

      saleClosed = true;

      require(fundingGoalReached);

      uint amount = this.balance;
      beneficiary.transfer(amount);
      FundTransfer(beneficiary, amount, false);
    }
    function pause() external {
      require(msg.sender == beneficiary);

      require(!paused);

      paused = true;
      Pause();
    }
    function changeStartTime(uint256 newStartTime) public {
      require(msg.sender == beneficiary);
      startTime = newStartTime;
    }
    function owner() public constant returns (address) {
        return beneficiary;
    }
    function currentTime() constant public returns (uint256 timestamp) {
      return block.timestamp;
    }
    function LOW_RANGE_RATE() constant public returns (uint256) {
      return 1;
    }
    function HIGH_RANGE_RATE() public constant returns (uint256) {
      return 1000000;
    }
    function safeWithdrawal() public afterEnd whenNotPaused {
      saleClosed = true;
      if (!fundingGoalReached) {
        uint amount = balanceOf[msg.sender];
        balanceOf[msg.sender] = 0;
        if (amount > 0) {
          msg.sender.transfer(amount);
          emit FundTransfer(msg.sender, amount, false);
          refundAmount = refundAmount.add(amount);
        }
      }
      saleClosed = false;
    }
}

