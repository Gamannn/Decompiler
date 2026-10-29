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
    ERC20Basic public tokenReward;
    uint256 public amountRaised;
    uint256 public refundAmount;
    uint256 public rate = 1;
    bool public paused = true;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public contributions;
    modifier isOwner() {
      require(msg.sender == beneficiary);
      _;
    }
    modifier atLeast(uint256 amount) {
        require(msg.value >= amount);
        _;
    }
    modifier onlyIfFundingOpen() {
        require(!saleClosed);
        _;
    }
    modifier onlyIfFundingNotClosed() {
        require(saleClosed);
        _;
    }
    modifier onlyIfFundingGoalNotReached() {
        require(!fundingGoalReached);
        _;
    }
    modifier onlyIfFundingGoalReached() {
        require(fundingGoalReached);
        _;
    }
    modifier onlyIfFundingCapNotReached() {
        require(!fundingCapReached);
        _;
    }
    modifier onlyIfFundingCapReached() {
        require(fundingCapReached);
        _;
    }
    modifier onlyIfPaused() {
        require(paused);
        _;
    }
    modifier onlyIfUnpaused() {
        require(!paused);
        _;
    }

    function () external payable onlyIfFundingOpen atLeast(minContribution) onlyIfFundingCapNotReached whenNotPaused {
        purchase();
    }
    function purchase() internal {
        uint256 amount = msg.value;
        uint256 newBalance = balanceOf[msg.sender].add(amount);

        balanceOf[msg.sender] = newBalance;
        amountRaised = amountRaised.add(amount);
        uint256 tokensToMint = rate.mul(amount);
        require(tokenReward.transferFrom(beneficiary, msg.sender, tokensToMint));
        ContributionsReceived(msg.sender, amount, 1);
        contributions[msg.sender] = contributions[msg.sender].add(amount);
        checkGoalMet();
        checkCapLimit();
    }
    function checkGoalMet() internal {
        if (!fundingGoalReached && amountRaised >= fundingGoal) {
            fundingGoalReached = true;
            beneficiary.AllocateTokens(beneficiary, amountRaised);
        }
    }
    function checkCapLimit() internal {
        if (!fundingCapReached && amountRaised >= fundingCap) {
            fundingCapReached = true;
            saleClosed = true;
            beneficiary.AllocateTokens(beneficiary, amountRaised);
        }
    }
    function terminate() isOwner public {
        saleClosed = true;
        tokenReward.transferOwnership(beneficiary);
    }
    function ownerUnlockFund() public onlyIfFundingGoalReached isOwner {
        fundingGoalReached = false;
    }
    function ownerAllocateTokens(address _beneficiary, uint256 _amount, uint256 _rate) isOwner onlyIfFundingNotClosed external {
        saleClosed = true;
        require(tokenReward.transfer(_beneficiary, _amount));
        balanceOf[_beneficiary] = balanceOf[_beneficiary].add(_amount);
        amountRaised = amountRaised.add(_amount);

        emit TokenPurchase(beneficiary, _beneficiary, _amount, _rate, 1);
        checkFundingGoal();
        checkFundingCap();
        saleClosed = false;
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
            emit CapReached(beneficiary, amountRaised);
        }
    }
    function changeEndTime(uint256 newTime) public isOwner {
        endTime = newTime;
    }
    function setRate(uint newRate) isOwner public {
        require(newRate >= 1 && newRate <= 200000);
        rate = newRate;
    }
    function unpause() public isOwner onlyIfPaused {
        super.unpause();
        Unpaused();
    }
    function ownerSafeWithdrawal() public isOwner onlyIfFundingNotClosed {
        saleClosed = true;
        require(fundingGoalReached);
        uint256 amountToSend = this.balance;
        beneficiary.transfer(amountToSend);
        emit FundTransfer(beneficiary, amountToSend, 0);
    }
    function pause() external isOwner onlyIfUnpaused {
        paused = true;
        Pause();
    }
    function changeStartTime(uint256 newStartTime) public isOwner {
        startTime = newStartTime;
    }
    function owner() public view returns (address) {
        return beneficiary;
    }
    function currentTime() public view returns (uint256 timestamp) {
        return block.timestamp;
    }
    function LOW_RANGE_RATE() public pure returns (uint256) {
        return 1;
    }
    function HIGH_RANGE_RATE() public pure returns (uint256) {
        return 1000000;
    }
    function safeWithdrawal() public onlyIfFundingGoalReached onlyIfUnpaused {
        saleClosed = true;
        if (!fundingGoalReached) {
            uint256 amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0) {
                msg.sender.transfer(amount);
                FundTransfer(msg.sender, amount, 0);
                refundAmount = refundAmount.add(amount);
            }
        }
        saleClosed = false;
    }
}
