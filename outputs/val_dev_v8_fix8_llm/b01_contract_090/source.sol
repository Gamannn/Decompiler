pragma solidity ^0.4.18;

library PausableBase { function pause() internal pure returns (uint256) { return 0; } }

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

contract owned {
    address public owner;

    function owned() public {
        owner = msg.sender;
    }

    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        owner = newOwner;
    }

}

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract SimplicityCrowdsale {
    using SafeMath for uint;
    address public beneficiary;
    uint public fundingGoal;
    uint public fundingCap;
    uint public minContribution;
    bool public fundingGoalReached = false;
    bool public fundingCapReached = false;
    bool public saleClosed = false;
    uint public startTime;
    uint public endTime;
    address public owner;
    uint public amountRaised;
    uint public refundAmount;
    uint public rate;
    bool public paused = false;
    Token public tokenReward;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public contributions;
    event GoalReached(address recipient, uint totalAmountRaised);
    event CapReached(address recipient, uint totalAmountRaised);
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
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is owned, BasicToken, SimplicityCrowdsale {
    event Unpause();
    event Approval(address, address, uint256);
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function increaseApproval (address _spender, uint _addedValue)
    returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
    returns (bool success) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function () payable afterStart beforeEnd whenNotPaused public {
        require(amountRaised < fundingCap);

        require(balanceOf[msg.sender] < minContribution);

        require(msg.value >= minContribution);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(msg.value);
        amountRaised = amountRaised.add(msg.value);
        uint tokensToMint = msg.value.mul(rate);
        bool minted = tokenReward.mint(msg.sender, tokensToMint);
        if (minted) {
            FundTransfer(msg.sender, msg.value, true);
            contributions[msg.sender] = contributions[msg.sender].add(msg.value);
            checkFundingState();
            checkFundingGoal();
        } else {
            revert();
        }
        saleClosed = false;
    }
    function checkFundingState() internal {
        if (!fundingGoalReached && amountRaised >= fundingGoal) {
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
    }
    function checkFundingGoal() internal {
        if (fundingGoalReached && amountRaised >= fundingCap) {
            fundingCapReached = true;
            saleClosed = true;
            CapReached(beneficiary, amountRaised);
        }
    }
    function terminate() external onlyOwner {
        saleClosed = true;
        tokenReward.terminate();
    }
    function ownerUnlockFund() external afterEnd onlyOwner {
        fundingGoalReached = false;
    }
    function ownerAllocateTokens(address _to, uint _amount, uint _rate) public onlyOwner whenNotPaused {
        require(tokenReward.allocateTokens(_to,_amount,_rate));
        balanceOf[_to] = balanceOf[_to].add(_amount);
        amountRaised = amountRaised.add(_amount);
        FundTransfer(_to, _amount, true);

        checkGoal();
        checkCap();

        saleClosed = false;
    }
    function checkGoal() internal {
        if (!fundingGoalReached && amountRaised >= fundingGoal) {
            fundingGoalReached = true;
            GoalReached(beneficiary, amountRaised);
        }
    }
    function checkCap() internal {
        if (!fundingCapReached && amountRaised >= fundingCap) {
            fundingCapReached = true;
            saleClosed = true;
            CapReached(beneficiary, amountRaised);
        }
    }
    function changeEndTime(uint _endTime) public onlyOwner {
        endTime = _endTime;
    }
    function setRate(uint _rate) public onlyOwner {
        require(_rate >= 1 && _rate <= 300000);
        rate = _rate;
    }
    function unpause() onlyOwner whenPaused public {
        paused = false;
        tokenReward.unpause();
        emit Unpause();
    }
    function ownerSafeWithdrawal() public onlyOwner {
        require(!saleClosed);

        saleClosed = true;
        uint balanceToSend = this.balance;
        beneficiary.transfer(balanceToSend);
        FundTransfer(beneficiary, balanceToSend, false);
        saleClosed = false;
    }
    function pause() external onlyOwner whenNotPaused {
      paused = true;
      PausableBase.pause();
    }
    function changeStartTime(uint _startTime) public onlyOwner {
        startTime = _startTime;
    }
    function currentTime() public view returns (uint _currentTime) {
        return now;
    }
    function LOW_RANGE_RATE() public view returns (uint) {
        return 1;
    }
    function HIGH_RANGE_RATE() public view returns (uint) {
        return 500000;
    }
    function safeWithdrawal() public afterEnd whenNotPaused {
        uint amount = balanceOf[msg.sender];
        balanceOf[msg.sender] = 0;
        if (amount > 0) {
            msg.sender.transfer(amount);
            FundTransfer(msg.sender, amount, false);
            refundAmount = refundAmount.add(amount);
        }
        saleClosed = true;
    }
}

contract Token is owned, StandardToken {

    string public name = "Simplicity";
    string public symbol = "SIMPL";
    uint8 public decimals = 18;
    uint256 public INITIAL_SUPPLY = 100000000000000000000000000;

    function Token() public {
        totalSupply = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
    }
}

