pragma solidity ^0.4.18;

contract Decompiled {


    function () external payable {

        require(msg.sender != ADDRESS_ZERO && endTimestamp == 0 && !ended);

        address _inAddress = msg.sender;
        uint256 _value = msg.value;

        createTokens(_inAddress, _value);
    }
    function createTokens(address _inAddress, uint256 _value) internal {

        uint256 _submitted = submitted + _value;

        if (_submitted > TOTAL_TOKENS) {

            uint256 _refund = _value - ((_submitted - TOTAL_TOKENS) - 1);

            _value = _value - _refund;

            _inAddress.transfer(_refund);
        }

        submitted = _submitted;

        uint256 _fees = calculateFees(_value, _submitted - _value);

        balances[_inAddress] += _fees;

        totalSupply += _fees;

        Transfer(ADDRESS_ZERO, _inAddress, _fees);

        Transfer(this, _inAddress, _fees);
    }
    function calculateFees(uint256 _value, uint256 _submitted) internal returns (uint256 fees) {

        if (endTimestamp == END) return FEE_PERCENTAGE * _value / 100;

        uint256 _tier = tier;

        assert(_tier < tiers.length);

        if (_submitted > tiers[_tier]) {

            uint256 _remainder = _submitted - tiers[_tier];

            uint256 _remainingValue = _value - _remainder;

            _tier++;

            assert(_tier < tiers.length);

            fees = (_remainingValue * rates[_tier]) + calculateFees(_value, _submitted - _value);
        } else {

            fees = _value * rates[_tier];
        }
    }
    function name() public view returns (string _name) {
        return NAME;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function tier() public view returns (uint256 _tier) {
        return tier_;
    }
    function totalSupply() external view returns (uint256 supply) {supply; }
    function restart() external {

        require(tier() == RESTART && now >= endTime());

        balances[this] *= 7000;

        payFees();

        _restart();
    }
    function _restart() internal {

        _init();

        submittedTokens = 0;
        paidTokens = 0;
        feesPaid = 0;

        endTime_ = now + 3 days;
        endTimeExtended_ = endTime_ + 1 day;
        endTimeSwap_ = endTimeExtended_ + 1 day;
        endTimeWait_ = endTimeSwap_ + 1 day;

        tokensLeftToMint_ = 0;
        tokensSubmitted_ = 0;
        tokensBalanceMinusFeesOutstanding_ = 0;

        developerFee_ = 0;
        foundationFee_ = 0;
        ownerFee_ = 0;
        devFee_ = 0;

        Developer.transfer(developerFee_ / 3);
        Foundation.transfer(foundationFee_ / 3);
        Owner.transfer(ownerFee_ / 3);

        emit Restart(endTime_, endTimeExtended_, endTimeSwap_);
    }
    function _init() internal {

        startTime_ = START;
        endTime_ = MIN_END_TIMESTAMP;
        endTimeExtended_ = MAX_END_TIMESTAMP;
        endTimeSwap_ = MIN_END_TIMESTAMP;
        endTimeWait_ = MIN_END_TIMESTAMP;

        tokensLeftToMint_ = TOTAL_TOKENS;
        tokensSubmitted_ = 0;
        tokensBalanceMinusFeesOutstanding_ = 0;

        developerFee_ = DEVELOPER_FEE;
        foundationFee_ = FOUNDATION_FEE;
        ownerFee_ = OWNER_FEE;
        devFee_ = DEV_FEE;

        Developer = ADDRESS_ZERO;
        Foundation = ADDRESS_ZERO;
        Owner = ADDRESS_ZERO;

        emit Init(startTime_, endTime_, endTimeExtended_, endTimeSwap_, endTimeWait_);
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    ) public returns (bool success) {

        uint256 allowance = allowed[_from][msg.sender];
        require(balances[_from] >= _value && allowance >= _value);

        balances[_to] += _value;
        balances[_from] -= _value;
        if (allowance < MAX_UINT256) {
            allowed[_from][msg.sender] -= _value;
        }
        Transfer(_from, _to, _value);

        return true;
    }
    function balanceMinusFeesOutstanding()
        public
        view
        returns (uint256)
    {
        return this.balance - (BALANCE_MINUS_FEES_OUTSTANDING + ((TOTAL_TOKENS - tokensSubmitted()) * 1530 / 10000));
    }
    function decimals() external view returns (uint8) {
        return DECIMALS;
    }
    function endTime() public view returns (uint256) { return _endTime; }
    function foundation() public view returns (address) { return _foundation; }
    function payFees() external {

        _payFees();

        uint256 feesPaid = (_submitted - _feesPaid) * FEES_PAID / FEE_PERCENTAGE;

        _feesPaid += feesPaid;

        _feesPaidThisTier = 0;

        if (feesPaid > 0) {

            _developerAddress.transfer(feesPaid / 3);

            _ownerAddress.transfer(feesPaid / 3);

            _devAddress.transfer(feesPaid / 3);
        }
    }
    function wait() public view returns (bool) { return _extended && !_waited; }
    function changeFoundation(address _foundation) external {
        require(msg.sender == foundation());
        foundation = _foundation;
    }
    function extended() public view returns (bool) { return extended; }
    function submitted() public view returns (uint256) { return submitted; }
    function balanceOf(address _owner) public view returns (uint256) { return balances[_owner]; }
    function swap() public view returns (bool) { return swap; }
    function owner() public view returns (address _owner) {
        return OWNER;
    }
    function dev() public view returns (address _dev) {
        return DEV;
    }
    function symbol() public view returns (string _symbol) {
        return SYMBOL;
    }
    function changeOwner(address _newOwner) external {
        require(msg.sender == owner);

        owner = _newOwner;
    }
    function transfer(address _to, uint256 _value) external returns (bool success);
    function checkState() internal {

        if (now < endTime()) {

            if (!extended && !wait) {

                if (tier == INITIAL_TIER) {

                    extended = true;
                    endTime_ = startTime + 12 days;
                    EndExtended();
                } else {

                    endTime_ = endTime + 12 days;
                    EndExtended();
                }
            }

        } else {

            if (wait) {

                wait = false;
                endTime_ = endTime_;
                EndWait();

            } else {

                endTime_ = endTime;
                EndPayFees();
            }
        }
    }
    function currentTier() public view returns (uint256 _currentTier) {

    	if (tier == 10) {
    		return 10;
    	} else {
    		return tier + 1;
    	}
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function leftInTier() public view returns (uint256 _leftInTier) {

    	if (tier == 10) {
    		return 0;
    	} else {
    		return tiers[tier] - tokensSubmitted;
    	}
    }
    function payRate() public view returns (uint256 _payRate) {
    	return payRate_;
    }
}


// dropped 1 malformed fragment(s) from the model output
