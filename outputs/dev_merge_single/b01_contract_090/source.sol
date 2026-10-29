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
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Crowdsale {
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
    Token public tokenReward;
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
        require(now >= endTime);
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

contract BasicToken is owned, ERC20Basic {

    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0 && balances[msg.sender] >= _value);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is owned, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;
    modifier whenFundingGoalNotReached() {
        require(!fundingGoalReached);
        _;
    }

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value > 0 && balances[_from] >= _value);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function increaseApproval (address _spender, uint _addedValue)
    public
    returns (bool success) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function decreaseApproval (address _spender, uint _subtractedValue)
    public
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

        uint amount = msg.value;
        require(amount >= minContribution);

        balanceOf[msg.sender] = balanceOf[msg.sender].add(amount);
        amountRaised = amountRaised.add(amount);
        uint tokens = amount.mul(rate);
        bool successful = tokenReward.transferFrom(owner, msg.sender, tokens);
        if (successful) {
            FundTransfer(msg.sender, amount, true);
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
            GoalReached(beneficiary, amountRaised);
        }
    }
    function checkFundingCap() internal {
        if (!fundingCapReached && amountRaised >= fundingCap) {
            fundingCapReached = true;
            saleClosed = true;
            GoalReached(beneficiary, amountRaised);
        }
    }
    function terminate() external onlyOwner {
        fundingCapReached = true;
        tokenReward.terminate();
    }
    function ownerUnlockFund() public afterEnd onlyOwner {
        fundingCapReached = false;
    }
    function ownerAllocateTokens(address _beneficiary, uint _amount, uint _rate) public onlyOwner {
        require(!saleClosed);
        saleClosed = true;
        require(tokenReward.allocateTokens(_beneficiary, _amount, _rate));

        balanceOf[_beneficiary] = balanceOf[_beneficiary].add(_amount);
        amountRaised = amountRaised.add(_amount);
        FundTransfer(_beneficiary, _amount, true);

        checkFundingState();
        checkFundingCapState();

        saleClosed = false;
    }
    function checkFundingState() internal {
        if (!fundingGoalReached) {
            if (amountRaised >= fundingGoal) {
                fundingGoalReached = true;
                GoalReached(owner, amountRaised);
            }
        }
    }
    function checkFundingCapState() internal {
        if (!fundingCapReached) {
            if (amountRaised >= fundingCap) {
                fundingCapReached = true;
                saleClosed = true;
                GoalReached(owner, amountRaised);
            }
        }
    }
    function changeEndTime(uint _endTime) public {
        require(msg.sender == owner);
        endTime = _endTime;
    }
    function setRate(uint _rate) public onlyOwner {
        require(_rate >= 1 && _rate <= 300000);
        rate = _rate;
    }
    function unpause() onlyOwner whenPaused public {
        saleClosed = false;
        super.unpause();
    }
    function paused() public view returns (bool currentlyPaused) {
        return paused;
    }
    function ownerSafeWithdrawal() public onlyOwner whenFundingGoalNotReached whenFinalized {
        uint amount = address(this).balance;
        beneficiary.transfer(amount);
        FundTransfer(beneficiary, amount, false);
        finalized = false;
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        PausableBase.pause();
    }
    function changeStartTime(uint _startTime) public {
        require(msg.sender == owner);
        startTime = _startTime;
    }
    function currentTime() public view returns (uint _currentTime) {
        return now;
    }
    function LOW_RANGE_RATE() public pure returns (uint) {
        return 1;
    }
    function HIGH_RANGE_RATE() public pure returns (uint) {
        return 3000000;
    }
    function safeWithdrawal() public afterEnd {
        require(!saleClosed);
        saleClosed = true;

        if (!fundingGoalReached) {
            uint amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if (amount > 0) {
                if (!msg.sender.send(amount)) {
                    revert();
                } else {
                    FundTransfer(msg.sender, amount, false);
                    refundAmount = refundAmount.add(amount);
                }
            }
        }

        saleClosed = false;
    }
}

contract Token is owned, StandardToken {

    string public name;
    string public symbol;
    uint8 public decimals;

    function Token(string _name, string _symbol, uint8 _decimals) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
    }

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value > 0 && balances[_from] >= _value);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }

    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(_value > 0 && balances[msg.sender] >= _value);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}

