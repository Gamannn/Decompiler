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

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);

    uint8 public decimals;
}

contract PreSale {
    using SafeMath for uint256;
    address public beneficiary;
    uint256 public fundingGoal;
    uint256 public fundingCap;
    uint256 public minContribution;
    bool public fundingGoalReached = false;
    bool public fundingCapReached = false;
    bool private _terminated = false;
    uint256 public startTime;
    uint256 public endTime;
    address public owner;
    uint256 public amountRaised;
    uint256 public refundAmount;
    uint256 public rate;
    bool public paused = false;
    ERC20BasicInterface public tokenReward;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public contributions;
    event GoalReached(address recipient, uint256 totalAmountRaised);
    event CapReached(address recipient, uint256 totalAmountRaised);
    event FundTransfer(address backer, uint256 amount, bool isContribution);
    modifier afterStart() {
        require(now > startTime);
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
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier afterTerminate() {
        require(_terminated);
        _;
    }
    modifier beforeTerminate() {
        require(!_terminated);
        _;
    }

    function () payable public whenNotPaused beforeEnd {
        require(balanceOf[msg.sender].add(msg.value) >= msg.value);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(msg.value);
        amountRaised = amountRaised.add(msg.value);
        uint256 tokenAmount = msg.value.mul(rate);
        bool success = tokenReward.transferFrom(owner, msg.sender, tokenAmount);
        if (success) {
            emit FundTransfer(msg.sender, msg.value, true);
            contributions[msg.sender] = contributions[msg.sender].add(msg.value);
            checkGoal();
            checkCap();
        } else {
            revert();
        }
    }
    function checkGoal() private {
        if (!fundingGoalReached && amountRaised >= fundingGoal) {
            fundingGoalReached = true;
            emit GoalReached(beneficiary, amountRaised);
        }
    }
    function checkCap() private {
        if (!fundingCapReached && amountRaised >= fundingCap) {
            fundingCapReached = true;
            emit CapReached(beneficiary, amountRaised);
        }
    }
    function terminate() external onlyOwner afterTerminate {
        _terminated = false;
        tokenReward.unpause();
    }
    function ownerUnlockFund() external afterEnd onlyOwner {
        fundingCapReached = false;
    }
    function ownerAllocateTokens(address receiver, uint256 value, uint256 dec) external onlyOwner whenPaused {
        require(tokenReward.allocateTokens(receiver, value, dec));
        balanceOf[receiver] = balanceOf[receiver].add(value);
        amountRaised = amountRaised.add(value);
        emit FundTransfer(receiver, value, true);
        finalize();
        resetState();
        paused = false;
    }
    function finalize() internal {
        if (!fundingGoalReached) {
            if (amountRaised >= fundingGoal) {
                fundingGoalReached = true;
                emit GoalReached(beneficiary, amountRaised);
            }
        } else if (!fundingCapReached) {
            if (amountRaised >= fundingCap) {
                fundingCapReached = true;
                emit CapReached(beneficiary, amountRaised);
            }
        }
    }
    function resetState() internal {
        saleClosed();
    }
    function changeEndTime(uint256 newEndTime) external onlyOwner {
        endTime = newEndTime;
    }
    function setRate(uint256 _rate) external onlyOwner {
        require((_rate >= 1) && (_rate <= 200000));
        rate = _rate;
    }
    function unpause() external onlyOwner whenPaused {
        paused = false;
        Unpause();
    }
    function ownerSafeWithdrawal() external onlyOwner afterTerminate {
        paused = true;
        require(fundingGoalReached);
        uint256 balanceToSend = this.balance;
        beneficiary.transfer(balanceToSend);
        FundTransfer(beneficiary, balanceToSend, false);
        paused = false;
    }
    function pause() external onlyOwner whenNotPaused {
        paused = true;
        PausableBase.pause();
    }
    function changeStartTime(uint256 newStartTime) external onlyOwner {
        startTime = newStartTime;
    }
    function saleClosed() public constant returns (bool) {
        return fundingGoalReached || fundingCapReached;
    }
    function currentTime() public view returns (uint256 _currentTime) {
        return now;
    }
    function LOW_RANGE_RATE() public pure returns (uint256) {
        return 1;
    }
    function HIGH_RANGE_RATE() public pure returns (uint256) {
        return 500000;
    }
    function safeWithdrawal() public afterEnd whenNotPaused {
        paused = true;
        if (!fundingGoalReached) {
            uint256 amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0) {
                msg.sender.transfer(amount);
                FundTransfer(msg.sender, amount, false);
                refundAmount = refundAmount.add(amount);
            }
        }
        paused = false;
    }
}

