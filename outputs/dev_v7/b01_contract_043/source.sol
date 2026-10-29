pragma solidity ^0.4.18;

contract EtherToken {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 public totalSupply;
    uint256 public submitted;
    uint256[] private balances;
    uint256[] private allowances;
    uint256 public tier;
    uint256 public endTime;
    string public name = "Ether Token";
    uint8 public decimals = 18;
    string public symbol = "ETH";
    bool public swap = false;
    bool public wait = true;
    bool public extended = false;
    uint256 public balanceMinusFeesOutstanding;
    uint256 public endTimePlusOneDay;
    uint256 public endTimePlusTwoDays;
    uint256 public endTimePlusThreeDays;
    uint256 public endTimePlusFourDays;
    uint256 public payRate;
    uint256 public balanceAtSwap;
    uint256 public balanceAtWait;
    uint256 public balanceAtExtended;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public foundation;
    address public owner;
    address public dev;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier isOwner() { require(msg.sender == owner); _; }
    modifier isNotSwapped() { require(!swap); _; }
    modifier isSwapped() { require(swap); _; }
    modifier isWaiting() { require(wait); _; }
    modifier isNotWaiting() { require(!wait); _; }
    modifier isExtended() { require(extended); _; }
    modifier isNotExtended() { require(!extended); _; }
    modifier isWithinLimits(uint256 _value) {
        require(_value <= MAX_UINT256);
        require(_value > 0);
        _;
    }

    function () payable isNotSwapped isWaiting isNotExtended external {
        uint256 value = msg.value;
        uint256 fees = 0;
        uint256 tokens = 0;
        uint256 remainingBalance = balanceMinusFeesOutstanding + value;
        if (remainingBalance > totalSupply) {

            fees = remainingBalance - totalSupply - 1;
            value -= fees;
            msg.sender.transfer(fees);
        }

        tier += value;
        tokens = calculateTokens(value, remainingBalance - fees);

        balanceOf[msg.sender] += tokens;
        submitted += tokens;

        Transfer(this, msg.sender, tokens);
    }
    function calculateTokens(uint256 _value, uint256 _balance) internal returns (uint256) {
        if (tier == 10) return 1000000000000000000;
        else {
            uint256 tokens = 0;
            uint256 remainingBalance = _balance;
            while (_value > 0) {
                if (remainingBalance <= balances[tier]) {
                    uint256 amount = balances[tier] - remainingBalance;
                    if (amount > _value) amount = _value;
                    tokens += amount * allowances[tier];
                    _value -= amount;
                    remainingBalance += amount;
                    tier++;
                } else {
                    tokens += _value * allowances[tier];
                    _value = 0;
                }
            }
            return tokens;
        }
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function restart()
        isExtended
        public
    {
        endTimePlusOneDay = now + 1 days;
        endTimePlusTwoDays = endTimePlusOneDay + 1 days;
        endTimePlusThreeDays = endTimePlusTwoDays + 1 days;
        endTimePlusFourDays = endTimePlusThreeDays + 1 days;
        balanceAtWait = this.balance * 2000 / 10000;
        pay();
        wait = false;
        swap = false;
        extended = false;
        tier = 0;
        submitted = 0;
        balanceMinusFeesOutstanding = 0;
        endTime = 0;
        Transfer(this, foundation, balanceAtWait / 3);
        Transfer(this, owner, balanceAtWait / 3);
        Transfer(this, dev, balanceAtWait / 3);
    }
    function pay()
        private
    {

        payForTokens(balanceMinusFeesOutstanding);

        uint256 fees = (balanceMinusFeesOutstanding - balanceAtSwap) * 1500 / 10000;

        balanceAtWait += fees;

        balanceMinusFeesOutstanding = 0;

        if (balanceAtWait > 0) {

            foundation.transfer(balanceAtWait / 3);
            owner.transfer(balanceAtWait / 3);
            dev.transfer(balanceAtWait / 3);
        }
    }
    function payForTokens(uint256 _amount)
        private
    {
        uint256 tokens = _amount / payRate;

        balanceOf[this] -= tokens;
        balanceOf[owner] += tokens;
        totalSupply += tokens;

        Transfer(this, owner, tokens);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns(bool success) {

        uint256 allowanceAmount = allowance[_from][msg.sender];
        require(balanceOf[_from] >= _value && allowanceAmount >= _value);

        balanceOf[_to] += _value;
        balanceOf[_from] -= _value;
        if (allowanceAmount < MAX_UINT256) {
            allowance[_from][msg.sender] -= _value;
        }

        Transfer(_from, _to, _value);
        return true;
    }
    function payFees() external {

        update();

        uint256 fees = (tier - balanceMinusFeesOutstanding) * 1530 / 10000;

        balanceMinusFeesOutstanding += fees;

        tier = balanceMinusFeesOutstanding;

        balanceAtSwap = 0;
        balanceAtWait = 0;
        balanceAtExtended = 0;

        if(fees > 0){

            foundation.transfer(fees / 3);
            owner.transfer(fees / 3);
            dev.transfer(fees / 3);

        }

    }
    function update() internal {

        if(now >= endTime && !swap){

            swap = true;

            endTime = now + 1 days;

            endTimePlusOneDay = now + 2 days;
            endTimePlusTwoDays = now + 3 days;
            endTimePlusThreeDays = now + 4 days;
            endTimePlusFourDays = now + 5 days;

            payRate = balanceMinusFeesOutstanding / 1000000000000000000;

        } else if(now >= endTimePlusOneDay && swap && wait){

            wait = false;

            endTime = now + 1 days;

            endTimePlusOneDay = now + 2 days;
            endTimePlusTwoDays = now + 3 days;
            endTimePlusThreeDays = now + 4 days;
            endTimePlusFourDays = now + 5 days;

            payRate = balanceMinusFeesOutstanding / 1000000000000000000;

        } else if(now >= endTimePlusTwoDays && swap && !wait){

            extended = true;

            endTime = now + 1 days;

            endTimePlusOneDay = now + 2 days;
            endTimePlusTwoDays = now + 3 days;
            endTimePlusThreeDays = now + 4 days;
            endTimePlusFourDays = now + 5 days;

            payRate = balanceMinusFeesOutstanding / 1000000000000000000;

        } else if(now >= endTimePlusThreeDays && swap && extended){

            endTime = now + 1 days;

            endTimePlusOneDay = now + 2 days;
            endTimePlusTwoDays = now + 3 days;
            endTimePlusThreeDays = now + 4 days;
            endTimePlusFourDays = now + 5 days;

            payRate = balanceMinusFeesOutstanding / 1000000000000000000;

        } else if(now >= endTimePlusFourDays && swap && extended){

            endTime = now + 1 days;

            endTimePlusOneDay = now + 2 days;
            endTimePlusTwoDays = now + 3 days;
            endTimePlusThreeDays = now + 4 days;
            endTimePlusFourDays = now + 5 days;

            payRate = balanceMinusFeesOutstanding / 1000000000000000000;

        }

    }
    function changeFoundation(address _receiver) public isOwner {
        foundation = _receiver;
    }
    function changeDev(address _receiver) public isOwner {
        dev = _receiver;
    }
    function changeOwner(address _receiver) public isOwner {
        owner = _receiver;
    }
    function transfer(address _to, uint256 _value) public returns(bool success) {

        require(balanceOf[msg.sender] >= _value);

        checkTime();

        if (_to == address(this)) {

            if (!wait) revert();
            else {

                if (balanceAtSwap == 0) calculateBalanceAtSwap();
                balanceAtSwap += _value * payRate / 1 ether;
                balance -= _value;
                emit Transfer(msg.sender, _to, _value);
            }

        } else {

            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            emit Transfer(msg.sender, _to, _value);
        }

        msg.sender.transfer(_value * payRate / 1 ether);
        return true;
    }
    function checkTime() private {

        if (now < endTime && !wait && !extended) {

            if (tier == 10) {

                wait = true;
                tier = 0;
                emit Wait(tier);
            } else if (endTime == 10) {

                wait = true;
                tier = 0;
                emit Wait(tier);
            } else {

                wait = true;
                emit Wait(tier);
            }

        } else if (wait) {

            wait = false;

            if (tier != 0) {

                balanceAtWait = balanceMinusFeesOutstanding;
                tier = 0;
            } else {

                balanceAtWait = balanceMinusFeesOutstanding;
                tier = 0;
            }

            emit BalanceAtWait(balanceAtWait);
        }
    }
    function calculateBalanceAtSwap() private {

        balanceAtSwap = (balanceMinusFeesOutstanding - balanceAtExtended) * 1530 / 1 ether;
        balance -= balanceAtSwap;
        balanceAtSwap /= 1 ether;
    }
    function currentTier() public view returns (uint256) {
        if (endTime == 10 days) {
            return 10;
        } else {
            return endTime + 1;
        }
    }
    function leftInTier() public view returns (uint256) {
        if(tier == 10) return 0;
        else return balances[tier] - submitted;
    }
}

