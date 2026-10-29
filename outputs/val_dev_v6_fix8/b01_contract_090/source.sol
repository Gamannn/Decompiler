pragma solidity ^0.4.18;

contract ERC20Basic { }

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

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    uint256 totalSupply_;

    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
}

contract Token {
    modifier whenNotPaused() { _; }
    modifier onlyOwner() { _; }
    string public constant name = "Sunnycoin";
    string public constant symbol = "SNY";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    address public founderAddress = 0x0;
    event FounderTransfer(address indexed to, uint value);
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Burn(address indexed burner, uint256 value);

    function Token() public {
        balances[msg.sender] = totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0 && balances[_from] >= _value && allowed[_from][msg.sender] >= _value);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0 && balances[msg.sender] >= _value);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }
    function burn(uint256 _value) public {
        require(_value > 0 && balances[msg.sender] >= _value);

        address burner = msg.sender;
        balances[burner] = balances[burner].sub(_value);
        totalSupply = totalSupply.sub(_value);
        Burn(burner, _value);
    }
    function founderTransfer(address _to, uint256 _value) public onlyOwner {
        require(_to != address(0));
        require(_value > 0 && balances[founderAddress] >= _value);

        balances[founderAddress] = balances[founderAddress].sub(_value);
        balances[_to] = balances[_to].add(_value);
        FounderTransfer(_to, _value);
    }
    function setFounderAddress(address _founderAddress) public onlyOwner {
        founderAddress = _founderAddress;
    }
    function () external payable {
        require(!paused);
        require(currentTime() < endTime());
        require(currentTime() >= startTime());

        require(msg.value >= minContribution());

        uint256 tokens = msg.value;

        balances[msg.sender] = balances[msg.sender].add(tokens);
        totalSupply = totalSupply.add(tokens);
        uint256 weiExchanged = tokenReward.mint(msg.sender, tokens);
        require(weiExchanged > 0);

        emit TokenPurchase(owner, msg.sender, tokens, 1);

        balances[msg.sender] = balances[msg.sender].sub(tokens);
        finalise();

        paused = false;
    }
    function terminate() external onlyOwner {
        saleClosed_ = true;
        tokenReward.terminate();
    }
    function ownerUnlockFund() external {
        require(currentTime() >= endTime());
        require(msg.sender == owner);

        unlocked = false;
    }
    function ownerAllocateTokens(address _beneficiary, uint256 _amount, uint256 _rate) public onlyOwner whenNotPaused {
        require(!saleClosed());
        super.ownerAllocateTokens(_beneficiary, _amount, _rate);

        balances[_beneficiary] = balances[_beneficiary].add(_amount);
        totalSupply = totalSupply.add(_amount);

        Allocation(_beneficiary, _amount, 1);

        finalize();
        saleClosed();
        saleClosed = false;
    }
    function rate() public view returns (uint256) {
        return currentRate;
    }
    function changeEndTime(uint256 _endTime) external onlyOwner {
        endTime = _endTime;
    }
    function endTime() public view returns (uint256) {
        return endTime_;
    }
    function setRate(uint256 _rate) external onlyOwner {
        require(_rate >= 1 && _rate <= 300000);
        rate = _rate;
    }
    function beneficiary() public view returns (address) {
        return owner;
    }
    function unpause() onlyOwner whenPaused public {
        super.unpause();
    }
    function contributions(address _contributor) public view returns (uint256) {
        return contributions_[_contributor];
    }
    function paused() public view returns (bool) {
        return pausedState;
    }
    function tokenReward() public view returns (Token) {
        return token;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function ownerSafeWithdrawal() external onlyOwner {
        require(!fundingGoalReached());
        saleClosed();
        uint balance = this.balance;
        Token(tokenReward).transfer(owner, balance);
        SaleClosed(false, false, owner, 0, 0);
    }
    function startTime() public view returns (uint256) {
        return startTime_;
    }
    function fundingGoal() public view returns (uint256) {
        return fundingGoal_;
    }
    function amountRaised() public view returns (uint256) {
        return weiRaised;
    }
    function pause() onlyOwner whenNotPaused public {
        paused = true;
        Pause();
    }
    function fundingCapReached() public view returns (bool) {
        return (this.balance >= fundingCap);
    }
    function changeStartTime(uint256 _startTime) external onlyOwner {
        startTime = _startTime;
    }
    function owner() public view returns (address) {
        return ownerAddress;
    }
    function minContribution() public view returns (uint256) {
        return minimumContribution;
    }
    function refundAmount() public view returns (uint256) {
        return refundAmount_;
    }
    function saleClosed() public view returns (bool) {
        return !paused;
    }
    function currentTime() public view returns (uint256) {
        return now;
    }
    function fundingGoalReached() public view returns (bool) {
        return goalReached;
    }
    function fundingCap() public view returns (uint256) {
        return fundingCap_;
    }
    function LOW_RANGE_RATE() public pure returns (uint256) {
        return 1;
    }
    function HIGH_RANGE_RATE() public pure returns (uint256) {
        return 100000000000000000000000000;
    }
    function safeWithdrawal() public {
        require(amountRaised() >= minimumFundingRaise());
        require(!fundingGoalReached());

        finalization();
        super.safeWithdrawal();
    }
    function finalization() internal {
        if (!fundingGoalReached()) {
            ownerUnlockFund();
        }
    }
}

contract StandardToken is ERC20, BasicToken, Token {

    mapping (address => mapping (address => uint256)) internal allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0 && balances[_from] >= _value && allowed[_from][msg.sender] >= _value);

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }

    function approve(address _spender, uint256 _value) public returns (bool) {
        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256) {
        return allowed[_owner][_spender];
    }

    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowed[msg.sender][_spender] = allowed[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }

}



