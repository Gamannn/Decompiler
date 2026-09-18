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
        var _allowance = allowed[_from][msg.sender];

        balances[_to] = balances[_to].add(_value);
        balances[_from] = balances[_from].sub(_value);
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

}

contract Token is StandardToken, Ownable {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    address private ownerAddress;
    bool private transferEnabled;
    event Transfer(address indexed from, address indexed to, uint256 value);

    function Token(string _name, string _symbol, uint8 _decimals, uint256 _totalSupply, address _ownerAddress) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
        totalSupply = _totalSupply;
        ownerAddress = _ownerAddress;
        balances[ownerAddress] = totalSupply;
        transferEnabled = false;
    }

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(transferEnabled || msg.sender == ownerAddress);
        return super.transfer(_to, _value);
    }

    function enableTransfer(bool _enabled) external onlyOwner {
        transferEnabled = _enabled;
    }
}

contract Crowdsale {
    using SafeMath for uint256;
    address public beneficiary;
    uint256 public fundingGoal;
    uint256 public fundingCap;
    uint256 public minContribution;
    bool public fundingGoalReached = false;
    bool public fundingCapReached = false;
    uint256 public startTime;
    uint256 public endTime;
    Token public tokenReward;
    uint256 public amountRaised;
    uint256 public refundAmount;
    bool public paused = false;
    bool public saleClosed = false;
    mapping(address => uint256) public contributions;
    mapping(address => uint256) public balanceOf;
    event GoalReached(address recipient, uint totalAmountRaised);
    event CapReached(address recipient, uint totalAmountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner() {
      require(msg.sender == owner);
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
    }
    function ownerUnlockFund() external {
        require(currentTime() >= endTime);
        require(msg.sender == beneficiary);
        fundingGoalReached = false;
    }
    function rate() public view returns (uint256) {
        return refundAmount;
    }
    function changeEndTime(uint256 newTime) public {
        require(msg.sender == beneficiary);
        endTime = newTime;
    }
    function setRate(uint256 newRate) public onlyOwner {
        require(newRate >= 1 && newRate <= 120000);
        refundAmount = newRate;
    }
    function unpause() onlyOwner whenPaused public {
      paused = false;
      Unpause();
    }
    function contributions(address contributor) public constant returns (uint256 contribution) {
        return contributions[contributor];
    }
    function balanceOf(address investor) public constant returns (uint256) {
        return balanceOf[investor];
    }
    function ownerSafeWithdrawal() public onlyOwner {
        require(saleClosed);
        saleClosed = true;
        if (!beneficiary.send(this.balance)) {
            revert();
        } else {
            FundTransfer(beneficiary, this.balance, false);
        }
    }
    function pause() external onlyOwner whenNotPaused {
        paused = true;
        Pause();
    }
    function changeStartTime(uint256 newStartTime) public {
        require(msg.sender == beneficiary);
        startTime = newStartTime;
    }
    function owner() public constant returns (address owner) {
        return tokenReward.owner();
    }
    function currentTime() public view returns (uint256 timestamp) {
        return block.timestamp;
    }
    function LOW_RANGE_RATE() public pure returns(uint256) {
        return 1;
    }
    function HIGH_RANGE_RATE() public pure returns(uint256) {
        return 70000;
    }
    function safeWithdrawal() public {
        require(amountRaised >= refundAmount);
        require(saleClosed);
        saleClosed = false;
        if (contributions[msg.sender] > 0) {
            uint256 amount = contributions[msg.sender];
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
    }
}

// dropped 2 malformed fragment(s) from the model output
