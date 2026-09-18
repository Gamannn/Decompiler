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

contract Token {
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function balanceOf(address _owner) public constant returns (uint256 balance);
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
    Token public tokenReward;
    uint256 public amountRaised;
    uint256 public refundAmount;
    mapping(address => uint256) public contributions;
    mapping(address => uint256) public balanceOf;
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
      require(now >= endTime);
      _;
    }
    modifier onlyOwner() {
      require(msg.sender == beneficiary);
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

    function terminate() external onlyOwner {
      fundingGoalReached = true;
      tokenReward.transfer(beneficiary, tokenReward.balanceOf(this));
    }
    function ownerUnlockFund() external onlyOwner {
      require(refundAmount < amountRaised);

      fundingCapReached = false;
    }
    function rate() public view returns (uint256) {
      return refundAmount;
    }
    function changeEndTime(uint256 newEndTime) external onlyOwner {
      endTime = newEndTime;
    }
    function setRate(uint256 newRate) external onlyOwner {
      require(newRate >= 1 && newRate <= 120000);
      refundAmount = newRate;
    }
    function unpause() external onlyOwner whenPaused {
      super.unpause();
      Unpause();
    }
    function contributions(address contributor) public view returns (uint256 contribution) {
      return contributions[contributor];
    }
    function paused() public view returns (bool) {
      return paused;
    }
    function balanceOf(address investor) public view returns (uint256) {
      return balanceOf[investor];
    }
    function ownerSafeWithdrawal() external onlyOwner afterEnd {
      require(!saleClosed);

      saleClosed = true;

      uint256 amount = this.balance;

      beneficiary.transfer(amount);

      emit FundTransfer(beneficiary, amount, false);
    }
    function pause() external onlyOwner whenNotPaused {
      super.pause();
      Pause();
    }
    function changeStartTime(uint256 newStartTime) external onlyOwner {
      startTime = newStartTime;
    }
    function owner() public view returns(address) {
      return beneficiary;
    }
    function currentTime() public view returns (uint256 timestamp) {
      return now;
    }
    function LOW_RANGE_RATE() public pure returns (uint256) {
      return 1;
    }
    function HIGH_RANGE_RATE() public pure returns (uint256) {
      return 70000;
    }
    function safeWithdrawal() external afterEnd whenNotPaused {
      require(refundAmount < amountRaised);

      fundingGoalReached = true;

      if (contributions[msg.sender] > 0) {
        uint256 amount = contributions[msg.sender];
        msg.sender.transfer(amount);
        FundTransfer(msg.sender, amount, false);
        amountRaised = amountRaised.add(amount);
      }

      fundingGoalReached = false;
    }
}

// dropped 2 malformed fragment(s) from the model output
