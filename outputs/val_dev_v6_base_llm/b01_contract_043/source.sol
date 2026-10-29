pragma solidity ^0.4.18;

contract Decompiled {
    event Waiting();
    uint256 public TIME_IN_EACH_TIER;
    uint256 public EXTENDED_TIME;
    uint256 public State;
    string public tokenSymbol;
    event Advanced(uint256);
    event Extended(uint256);
    uint256 public feesOutstanding;
    event Restart(uint256, uint256, uint256);
    uint256 public MAX_UINT256;
    uint256 public _lastBlock;
    uint256 public _startTime;
    uint256 public feesPerEth;
    event Approval(address, address, uint256);
    string public tokenName;
    mapping(address => uint256) public prices;
    mapping(address => uint256) public fees;
    modifier status() { _; }
    function issued() internal { }
    event Transfer(uint256, address, address);


    function () external payable {

        require(msg.sender != address(0) && tier() != 10 && !paused() && !stopped());

        _payForTokens(msg.sender, msg.value);
    }
    function _payForTokens(address _customerAddress, uint256 _submitted) internal returns(uint256) {

        uint256 feesPaid = 0;

        uint256 amountLeftToSubmit = _submitted;

        uint256 amountLeftToIssue = _submitted + submitted();

        if(amountLeftToIssue > totalSupply()) {

            amountLeftToSubmit -= (amountLeftToIssue - totalSupply()) - 1;

            _customerAddress.transfer(_submitted - amountLeftToSubmit);

        }

        submitted() += amountLeftToSubmit;

        uint256 tokensIssued = calculateTokens(amountLeftToSubmit, false);

        balanceOf[_customerAddress] += tokensIssued;

        issued() += tokensIssued;

        Transfer(this, _customerAddress, tokensIssued);

        Transfer(this, this, tokensIssued);

        return tokensIssued;
    }
    function paused() internal view returns(bool) { return status == status.Paused; }
    function stopped() internal view returns(bool) { return status == State.Stopped; }
    function calculateTokens(uint256 _ether, bool _includeFees) internal view returns(uint256) {

        if(tier() == 10) return _ether * 750000000000000;

        uint256 _tier = tier();

        uint256 _feesPaid = 0;

        uint256 _tokensIssued = 0;

        while(_ether > 0 && _tier < _tier.length) {

            uint256 _remainingTierAmount = tiers[_tier] - leftInTier();

            uint256 _remainingTierTokens = calculateTokensAtCurrentPrice(_remainingTierAmount, true);

            if(_ether >= _remainingTierAmount) {

                _ether -= _remainingTierAmount;

                _tokensIssued += _remainingTierTokens;

                _feesPaid += (_remainingTierAmount - _remainingTierTokens) * fees[_tier];

                _tier++;

            } else {

                uint256 _partialTierTokens = calculateTokensAtCurrentPrice(_ether, true);

                _tokensIssued += _partialTierTokens;

                _feesPaid += (_ether - _partialTierTokens) * fees[_tier];

                break;

            }
        }

        if(_includeFees) return _tokensIssued + _feesPaid;

        return _tokensIssued;
    }
    function calculateTokensAtCurrentPrice(uint256 _value, bool _includeFees) internal view returns(uint256) {

        if(tier() == 10) return _value * 750000000000000;

        uint256 _feesPaid = 0;

        uint256 _tokensIssued = 0;

        uint256 _remainingValue = _value;

        uint256 _tier = tier();

        while(_remainingValue > 0 && _tier < tiers.length) {

            uint256 _remainingTierAmount = tiers[_tier] - leftInTier();

            if(_remainingValue >= _remainingTierAmount) {

                _remainingValue -= _remainingTierAmount;

                _tokensIssued += _remainingTierAmount * prices[_tier];

                _feesPaid += (_remainingTierAmount - (_remainingTierAmount * prices[_tier])) * fees[_tier];

                _tier++;

            } else {

                uint256 _partialTierTokens = _remainingValue * prices[_tier];

                _tokensIssued += _partialTierTokens;

                _feesPaid += (_remainingValue - _partialTierTokens) * fees[_tier];

                break;

            }
        }

        if(_includeFees) return _tokensIssued + _feesPaid;

        return _tokensIssued;
    }
    function name() public view returns (string _name) {
        return tokenName;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function tier() public view returns(uint256 _tier) {
        return tier;
    }
    function totalSupply() external view returns (uint256);
    function restart() external {

        require(extended() && now >= endTime());

        feesPerEth = this.balance * 2000 / 10000;

        _payFees();

        _restart();
    }
    function _payFees() internal {

        _updateState();

        uint256 feesToPay = (submitted() - feesPaid()) * 1530 / 10000;

        _feesPaid += feesToPay;

        _setFeesCollected = 0;
        _feesPaid = 0;

        if(feesToPay > 0) {

            address devAddress = dev();
            assert(devAddress.send(feesToPay / 3));

            address foundationAddress = foundation();
            assert(foundationAddress.send(feesToPay / 3));

            address ownerAddress = owner();
            assert(ownerAddress.send(feesToPay / 3));
        }
    }
    function _updateState() internal {

        currentTier = _setTier();

        _startTime = endTime() + 1 days;

        endTime = _startTime + 1 weeks;

        _lastBlock = block.number;

        _lastBlock = _firstBlock + 1 weeks;

        _feesPaid = 0;
    }
    function _restart() internal {

        _feesPaid_ = 0;

        _feesCollected = 0;

        _feesPaid = 0;

        feesPerEth = 0;

        _setSubmitted = 0;

        emit Restart(_startTime, _endTime, _firstBlock);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        uint256 allowance = allowance[_from][msg.sender];
        require(balances[_from] >= _value && allowance >= _value);
        balances[_to] += _value;
        balances[_from] -= _value;
        if (allowance < MAX_UINT256) {
            allowed[_from][msg.sender] -= _value;
        }
        Transfer(_from, _to, _value);

        return true;
    }
    function balanceMinusFeesOutstanding() public view returns(uint256) {
        return this.balance - (feesOutstanding + ((submitted - feesOutstanding) * 1530 / 10000));
    }
    function decimals() public view returns (uint8 _decimals) {
        return 18;
    }
    function endTime() public view returns (uint256) { return endTime; }
    function foundation() public view returns (address _foundation) {
        return foundationAddress;
    }
    function _extend()
        internal
    {
        uint256 newEndTime = endTime() + 1 weeks;

        _setEndTime(newEndTime);

        emit Extended(newEndTime);
    }
    function _advance()
        internal
    {
        _clearState();

        emit Advanced(tier());
    }
    function _initState()
        internal
    {
        _setSubmitted(0);
        _setFeesPaid(0);
        _setFeesCollected(0);
        _setFeesPending(0);
        _setTier(1);
        _setEndTime(_startTime() + 1 weeks);
    }
    function _clearState()
        internal
    {
        _setSubmitted(0);
        _setFeesPaid(0);
        _setFeesCollected(0);
        _setFeesPending(0);
        _setTier(tier() + 1);
        _setEndTime(endTime() + 1 weeks);
    }
    function _setEndTime(uint256 time)
        internal
    {
        endTime_ = time;
    }
    function _setSubmitted(uint256 amount)
        internal
    {
        submitted = amount;
    }
    function _setFeesPaid(uint256 amount)
        internal
    {
        _feesPaid = amount;
    }
    function _setFeesCollected(uint256 amount)
        internal
    {
        _feesCollected = amount;
    }
    function _setFeesPending(uint256 amount)
        internal
    {
        _setFeesPending = amount;
    }
    function _setTier(uint256 tier)
        internal
    {
        _tier = tier;
    }
    function wait()
        public
        view
        returns(bool)
    {
        return !extended();
    }
    function changeFoundation(address _receiver) external {
        require(msg.sender == dev());
        foundation() = _receiver;
    }
    function extended() public view returns(bool) { return extended; }
    function submitted() public view returns(uint256) { return submitted; }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balance[_owner];
    }
    function swap()
        public
        view
        returns(bool)
    {
        return extended();
    }
    function changeDev(address _dev) external {
        require(msg.sender == dev);
        dev = _dev;
    }
    function owner() public view returns (address) {
        return owner;
    }
    function dev() public view returns (address _dev) {
        return devAddress;
    }
    function symbol() public view returns (string _symbol) {
        return tokenSymbol;
    }
    function changeOwner(address _newOwner) external {
        require(msg.sender == owner);
        owner = _newOwner;
    }
    function transfer(address _to, uint256 _amount) external returns (bool success) {

        require(balances[msg.sender] >= _amount);

        checkState();

        if (_to == address(this)) {

            require(status != State.Closed);
            balances[msg.sender] -= _amount;
            submitted += _amount;

            uint256 etherValue = submitted * 1530 / 10000;
            _setFeesCollected = etherValue;
            submitted -= etherValue;

            uint256 etherToSend = this.balance - feesCollected;
            etherToSend /= submitted;

            assert(etherToSend <= this.balance);

            msg.sender.transfer(etherToSend);
        } else {

            balances[msg.sender] -= _amount;
            balances[_to] += _amount;
            Transfer(msg.sender, _to, _amount);
            msg.sender.transfer(_amount * 1 ether / 1 ether);
        }

        return true;
    }
    function checkState() internal {

        if (now < endTime && State != State.Closed && state != State.Extended) {

            if (leftInTier() == 0) {

                state = State.Extended;
                endTime = startTime + EXTENDED_TIME;
                Extended(endTime);
            } else if (tier == 10) {

                state = State.Extended;
                endTime = startTime + EXTENDED_TIME;
                Extended(endTime);
            } else {

                endTime = startTime + TIME_IN_EACH_TIER;
                state = State.Waiting;
                Waiting();
            }
        }
    }
    function currentTier()
        public
        view
        returns(uint256)
    {
        if(tier() == 10){
            return 10;
        } else {
            return tier() + 1;
        }
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function leftInTier()
        public
        view
        returns(uint256)
    {
        if(tier() == 10) return 0;
        else return tier[tier()] - submitted();
    }
    function payRate() public view returns(uint256) { return payRate; }
}


// dropped 2 malformed fragment(s) from the model output
