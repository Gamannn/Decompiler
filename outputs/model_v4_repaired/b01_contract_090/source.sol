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

contract Token is Ownable, StandardToken {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public INITIAL_SUPPLY;
    address public ownerAddress;
    bool public transferEnabled = false;
    event TransferEnabled(bool _enabled);

    function Token() public {
        name = "TestToken";
        symbol = "TST";
        decimals = 18;
        INITIAL_SUPPLY = 10000 * (uint256(10) ** decimals);
        totalSupply_ = INITIAL_SUPPLY;
        balances[msg.sender] = INITIAL_SUPPLY;
        ownerAddress = msg.sender;
    }

    function enableTransfer() external onlyOwner {
        require(!transferEnabled);
        transferEnabled = true;
        TransferEnabled(true);
    }

    function disableTransfer() external onlyOwner {
        require(transferEnabled);
        transferEnabled = false;
        TransferEnabled(false);
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0 && _value <= balances[msg.sender]);
        require(transferEnabled || msg.sender == ownerAddress);

        return super.transfer(_to, _value);
    }

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value > 0 && _value <= balances[_from]);
        require(transferEnabled || msg.sender == ownerAddress);

        return super.transferFrom(_from, _to, _value);
    }
}

contract ERC20Basic {
    uint256 public totalSupply;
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

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[msg.sender]);

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));
        require(_value <= balances[_from]);
        require(_value <= allowed[_from][msg.sender]);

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
    function terminate() external {
        require(msg.sender == beneficiary);
        saleClosed = true;
        forwardFunds();
    }
    function forwardFunds() internal {
        tokenReward.ownerUnlockFund();
    }
    function ownerUnlockFund() external {
        require(refundAmount >= fundingCap);
        require(msg.sender == beneficiary);
        fundingCapReached = false;
    }
    function rate() public view returns (uint256) {
        return rate;
    }
    function changeEndTime(uint256 _endTime) external onlyOwner {
        endTime = _endTime;
    }
    function endTime() public view returns (uint256) {
        return endTime;
    }
    function setRate(uint256 _rate) external onlyOwner {
        require(_rate >= 1 && _rate <= 200000);
        rate = _rate;
    }
    function beneficiary() public constant returns (address) {
        return beneficiary;
    }
    function unpause() public onlyOwner whenPaused {
        paused = false;
        Unpaused();
    }
    function contributions(address contributor) public constant returns (uint256 contribution) {
        return contributions[contributor];
    }
    function paused() public view returns (bool currentlyPaused) {
        return paused;
    }
    function tokenReward() public constant returns (Token reward) {
        return tokenReward;
    }
    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balanceOf[_owner];
    }
    function ownerSafeWithdrawal() public onlyOwner afterEnd {
        require(!saleClosed);
        saleClosed = true;
        uint amount = this.balance;
        beneficiary.send(amount);
        FundTransfer(beneficiary, amount, false);
    }
    function startTime() public view returns (uint256) {
        return startTime;
    }
    function fundingGoal() public view returns (uint256) {
        return fundingGoal;
    }
    function amountRaised() public constant returns (uint256) {
        return amountRaised;
    }
    function pause() public onlyOwner whenNotPaused {
        paused = true;
        Pause();
    }
    function fundingCapReached() public constant returns (bool) {
        return fundingCapReached;
    }
    function changeStartTime(uint256 _startTime) external onlyOwner {
        startTime = _startTime;
    }
    function owner() public view returns (address) {
        return tokenReward.owner();
    }
    function minContribution() public view returns (uint256) {
        return minContribution;
    }
    function refundAmount() public view returns (uint256) {
        return refundAmount;
    }
    function saleClosed() public view returns (bool) {
        return saleClosed;
    }
    function currentTime() public view returns (uint256 timestamp) {
        return block.timestamp;
    }
    function fundingGoalReached() public view returns (bool) {
        return fundingGoalReached;
    }
    function fundingCap() public view returns (uint256) {
        return fundingCap;
    }
    function LOW_RANGE_RATE() public pure returns (uint256) {
        return 1;
    }
    function HIGH_RANGE_RATE() public pure returns (uint256) {
        return 1000000;
    }
    function safeWithdrawal() public afterEnd whenNotPaused {
        require(paused = true);
        if (!fundingGoalReached) {
            uint amount = contributions[msg.sender];
            contributions[msg.sender] = 0;
            if (amount > 0) {
                if (!msg.sender.send(amount)) {
                    revert();
                } else {
                    FundTransfer(msg.sender, amount, false);
                    amountRaised = amountRaised.add(amount);
                }
            }
        }
        saleClosed = true;
    }
}

// dropped 2 malformed fragment(s) from the model output
