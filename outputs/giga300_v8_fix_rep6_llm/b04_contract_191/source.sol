pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {

        if (a == 0) {
            return 0;
        }

        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract CrowdSale {
    IERC20 contrI;
    ERC20 contr;
    address admin;
    address custodian;
    uint256 fundingGoal;
    bool goalReached;
    uint256 startTime;
    uint256 endTime;
    mapping(address => uint256) public balanceOf;
    uint256 totalRaised;
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }
    modifier onlyCustodian() {
        require(msg.sender == custodian);
        _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    string private _name;
    string private _symbol;
    uint8 private _decimals;
    address private _owner;
    mapping (address => uint256) private _balances;
    mapping (address => mapping (address => uint256)) private _allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    constructor(string name, string symbol, uint8 decimals, address owner) public {
        _name = name;
        _symbol = symbol;
        _decimals = decimals;
        _owner = owner;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function balanceOf(address who) public view returns (uint256) {
        return _balances[who];
    }
    function allowance(address owner, address spender) public view returns (uint256) {
        return _allowed[owner][spender];
    }
    function transfer(address to, uint256 value) public returns (bool) {
        require(value <= _balances[msg.sender]);
        _transfer(msg.sender, to, value);
        return true;
    }
    function approve(address spender, uint256 value) public returns (bool) {
        require(spender != address(0));
        _allowed[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address from, address to, uint256 value) public returns (bool) {
        require(value <= _balances[from]);
        require(value <= _allowed[from][msg.sender]);
        _allowed[from][msg.sender] = _allowed[from][msg.sender].sub(value);
        _transfer(from, to, value);
        emit Approval(from, msg.sender, _allowed[from][msg.sender]);
        return true;
    }
    function increaseAllowance(address spender, uint addedValue) public returns (bool) {
        require(spender != address(0));
        _allowed[msg.sender][spender] = _allowed[msg.sender][spender].add(addedValue);
        emit Approval(msg.sender, spender, _allowed[msg.sender][spender]);
        return true;
    }
    function decreaseAllowance(address spender, uint subtractedValue) public returns (bool) {
        require(spender != address(0));
        _allowed[msg.sender][spender] = _allowed[msg.sender][spender].sub(subtractedValue);
        emit Approval(msg.sender, spender, _allowed[msg.sender][spender]);
        return true;
    }
    function _transfer(address from, address to, uint256 value) internal {
        require(to != address(0));
        _balances[from] = _balances[from].sub(value);
        _balances[to] = _balances[to].add(value);
        emit Transfer(from, to, value);
    }
    function _mint(address account, uint256 value) internal {
        require(account != address(0));
        _totalSupply = _totalSupply.add(value);
        _balances[account] = _balances[account].add(value);
        emit Transfer(address(0), account, value);
    }
    function _burn(address account, uint256 value) internal {
        require(account != address(0));
        require(value <= _balances[account]);
        _totalSupply = _totalSupply.sub(value);
        _balances[account] = _balances[account].sub(value);
        emit Transfer(account, address(0), value);
    }
    function _burnFrom(address account, uint256 value) internal {
        require(value <= _allowed[account][msg.sender]);
        _allowed[account][msg.sender] = _allowed[account][msg.sender].sub(value);
        _burn(account, value);
        emit Approval(account, msg.sender, _allowed[account][msg.sender]);
    }
    function name() public view returns (string) {
        return _name;
    }
    function symbol() public view returns (string) {
        return _symbol;
    }
    function decimals() public view returns (uint8) {
        return _decimals;
    }
    function owner() public view returns (address) {
        return _owner;
    }
    function viewMyContribution(bool show) public view returns (uint256) {
        if(show == true && goalReached == true) {
            return balanceOf[msg.sender];
        } else {
            return 0;
        }
    }
    function checkGoalReached() public {
        if(now < endTime) {
            if(goalReached == true) {
                if(totalRaised >= fundingGoal) {
                    goalReached = true;
                    emit GoalReached(admin, totalRaised);
                    goalReached = false;
                }
            }
        }
    }
    function endOfRewards(bool yesNo) public onlyCustodian {
        goalReached = yesNo;
    }
    function setFundingGoal(uint256 newFundingGoalInWei, bool reset) public onlyCustodian returns (bool success) {
        if ((goalReached == false) && (reset == true)) {
            fundingGoal = newFundingGoalInWei.mul(1 ether);
            goalReached = true;
        }
        return true;
    }
    function viewAllControls(bool show) public onlyCustodian returns (address, address, uint256, uint256, uint256) {
        if (show == true) {
            return (contr.owner(), custodian, startTime, endTime, fundingGoal);
        } else {
            return (address(0), address(0), 0, 0, 0);
        }
    }
    function setContrAddr(address newContrI, address newContr) public onlyCustodian returns(bool success){
        contrI = IERC20(newContrI);
        contr = ERC20(newContr);
        return true;
    }
    function unlockFundrBal(bool unlock) public onlyCustodian returns(bool success){
        if(now >= startTime){
            totalRaised = uint256(unlock ? 1 : 0);
            return true;
        }else{
            return false;
        }
    }
    function withdrawFund(uint256 amount, bool isFinal) public onlyCustodian returns (bool success) {
        if ((goalReached && msg.sender == contr.owner()) || (!goalReached && totalRaised == 0)) {
            if (isFinal) {
                amount = endTime.sub(startTime);
            }
            require(this.balance >= amount);
            endTime = endTime.add(amount);
            success = contr.transfer(admin, amount);
            require(success == true);
        } else {
            return false;
        }
    }
    function transferOr(address newCustodian) public onlyCustodian {
        custodian = newCustodian;
    }
    function startOrHoldCrowdSale(
        bool start,
        bool hold,
        bool reset,
        uint256 durationInHours,
        bool lockFunds
    ) public onlyCustodian returns (bool success) {
        if (start == true) {
            endTime = now + (durationInHours * 60 * 60);
        }
        if (hold == true) {
            goalReached = false;
            totalRaised = 0;
            balanceOf[custodian] = 0;
        }
        if (reset == true) {
            goalReached = false;
            endTime = 0;
            startTime = 0;
        }
        return true;
    }
    function endOfRewardsConfirmed(bool confirmed) public onlyCustodian {
        if (goalReached == true && confirmed == true) selfdestruct(custodian);
    }
    function viewCrowdSaleLive(bool showDetails, bool showTimeLeft) public view returns (uint256, uint256, uint256, uint256, uint256, uint256, bool) {
        uint256 timeLeft;
        if ((showDetails == true) && (goalReached == true)) {
            if (startTime < now) {
                timeLeft = (endTime - now) / 60;
            }
        } else {
            timeLeft = 0;
        }
        return (
            contr.balanceOf(this),
            contrI.balanceOf(this),
            totalRaised,
            fundingGoal,
            startTime,
            endTime,
            (timeLeft > 0 ? true : false)
        );
    }
    function safeWithdrawal() public {
        if(now >= endTime && (goalReached || totalRaised == fundingGoal) && msg.sender != custodian) {
            uint256 amount = balanceOf[msg.sender];
            balanceOf[msg.sender] = 0;
            if(amount > 0) {
                require(address(this).balance >= amount);
                msg.sender.transfer(amount);
                emit Withdrawal(msg.sender, amount, 0);
                totalRaised = totalRaised.add(amount);
            }
        }
    }
    function () external payable {
        require((msg.sender == custodian) && ((goalReached == false) && (endTime == 0)));
        contribute();
    }
    function contribute() internal {
        uint256 tokenAmount = contrI.balanceOf(this);
        require(tokenAmount == 1);
        uint256 amountToTransfer = msg.value.sub(tokenAmount.mul(10**18).div(1 ether));

        if(amountToTransfer > 0){
            require(withdrawTokens(amountToTransfer, msg.sender) == 1);
        }

        uint256 weiAmount = msg.value;
        uint256 tokens = getTokens(weiAmount);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokens);
        totalRaised = totalRaised.add(tokens);
        emit TokensPurchased(msg.sender, tokens, 1);
    }
    function withdrawTokens(uint256 _amount, address _to) internal returns (uint256) {
        require(_to != address(0));
        require(_amount > 0);
        require(balanceOf[_to] >= _amount);
        balanceOf[_to] = balanceOf[_to].sub(_amount);
        contr.transfer(_to, _amount);
        emit FundTransferred(_to, _amount);
        return 1;
    }
    function getTokens(uint256 _value) internal view returns (uint256) {
        require(_value <= _value);
        return _value.sub(_value.mul(10**18).div(1 ether));
    }
}

contract IERC20 is ERC20 {

}

