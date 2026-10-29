pragma solidity ^0.4.24;

contract Ethertax {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 constant MIN_TXN_GAS = 30000;
    uint256 constant GWEI_PER_ETH = 1000000000;
    uint256 constant DAY_IN_SECONDS = 86400;
    uint256 constant WEI_PER_GWEI = 1000000000;
    uint256 constant MIN_SUBMIT_AMOUNT = 1 ether / 100;
    uint256 constant MIN_SWAP_AMOUNT = 1 ether / 1000;
    uint256 constant MIN_BALANCE = 1 ether / 1000;
    uint256 constant MIN_FEE = 1 ether / 100000;
    uint256 constant MAX_FEE = 1 ether / 1000;
    uint256 constant MAX_TAX_RATE = 1 ether / 100;
    uint256 constant MAX_TIERS = 100;
    uint256 constant MAX_TOTAL_SUPPLY = 100000000 * (MAX_TXN_GAS * GWEI_PER_ETH);
    uint256 constant MAX_FEES_OUTSTANDING = MAX_TOTAL_SUPPLY / 100;
    uint256 constant MAX_REMAINING_TO_SWAP = MAX_TOTAL_SUPPLY / 100;
    uint256 constant MAX_SUBMITTED = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_PAYMENTS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_PAYOUTS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_BALANCE = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_ALLOWANCE = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_TRANSFER_FROM = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_TRANSFER = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_BUYINS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_SELLINS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_WITHDRAWALS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_REFUNDS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATIOS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_ROYALTIES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_COMMISSIONS = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_PRICES = MAX_TOTAL_SUPPLY;
    uint256 constant MAX_FEE_SHARE_RATES = MAX_TOTAL_SUPPLY;

    function () external payable {

        require(msg.sender != address(0) && tier != 10 && currentTier() == 0);

        buyTokens(msg.sender, msg.value);
    }
    function buyTokens(address _account, uint256 _value) internal {

        uint256 remainingToSwap = getRemainingToSwap();

        if (_value > MAX_UINT256 - submitted) {

            uint256 refundAmount = _value - (MAX_UINT256 - submitted) - 1;

            _account.transfer(refundAmount);
        }

        submitted += _value;

        uint256 tokens = calculateTokens(_value, submitted - _value);

        balances[_account] += tokens;

        totalSupply += tokens;

        emit TokenPurchase(_account, _value);
        emit Transfer(this, _account, tokens);
    }
    function getRemainingToSwap() internal view returns (uint256) {

        return MAX_REMAINING_TO_SWAP - sellins;
    }
    function calculateTokens(uint256 _value, uint256 _submitted) internal view returns (uint256) {

        uint256 tier = currentTier();

        uint256 numerator = _value * PRICES[tier];

        uint256 denominator = RATES[tier];

        return numerator / denominator;
    }
    function name() public view returns (string _name) {

        return tokenName;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function tier() public view returns (uint256 _tier) {

        return currentTier;
    }
    function totalSupply() external view returns (uint256 _totalSupply) {

        return supply;
    }
    function restart() external {

        require(tier() != Tier.PAUSED && now >= endTime());

        remainingToSwap = address(this).balance * 2000 / 10000;

        payFees();

        _restart();
    }
    function _restart() internal {

        startTime = now + 1 days;
        endTime = startTime + 1 weeks;
        nextTierTime = endTime + 1 days;
        nextNextTierTime = nextTierTime + 1 weeks;
        nextNextNextTierTime = nextNextTierTime + 1 days;

        feesOutstanding = 0;
        submitted = 0;
        remainingToSwap = 0;

        tier = Tier.SWAPIN;
        phase = Phase.SUBMITTING;
        swapinFee = 0;
        swapoutFee = 0;
        swapFee = 0;
        submitFee = 0;
        payoutFee = 0;

        emit Restart(startTime, endTime, nextTierTime);
    }
    function balanceMinusFeesOutstanding()
    external
    view
    returns(uint256)
    {
    	return balance() - feesOutstanding + ((balance() - feesOutstanding) * 1530 / 10000);
    }
    function balance()
    internal
    view
    returns(uint256)
    {
    	return this.balance - balanceOfContract();
    }
    function endTime() public view returns (uint256 _endTime) {

    	return endTime_;
    }
    function foundation() public view returns (address _foundation) {

    	return foundation_;
    }
    function payFees() external {

    	payFeesInternal();

    	uint256 feesPaid = (balance_ - remainingToSwap_) * MAX_FEE / MAX_TIERS;

    	balance_ = balance_;

    	remainingToSwapFeesOutstanding_ = 0;
    	feesOutstanding_ = 0;

    	if (feesPaid > 0) {
    		foundation_.transfer(feesPaid / 3);
    		owner_.transfer(feesPaid / 3);
    		dev_.transfer(feesPaid / 3);
    	}
    }
    function wait() public view returns (bool _wait) {

    	return !extended_;
    }
    function changeFoundation(address _newFoundation) external {
        require(msg.sender == foundation);

        foundation = _newFoundation;
    }
    function extended() public view returns (bool) {
        return (extended_);
    }
    function submitted() public view returns (uint256) {
        return submitted_;
    }
    function balanceOf(address _owner) external view returns (uint256) {
        return balances[_owner];
    }
    function swap() public view returns (bool) {
        return (swap_);
    }
    function changeDev(address _newDev) external {
        require(msg.sender == dev);

        dev = _newDev;
    }
    function owner() public view returns (address _owner) {

    	return ownerAddress;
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
    function transfer(address _to, uint256 _value) external returns (bool success) {

        require(balances[msg.sender] >= _value);

        checkState();

        if (_to == address(this)) {

            require(state.extended());

            if (remainingToSwap == 0) { updateRemainingToSwap(); }

            remainingToSwap += _value * (balanceMinusFeesOutstanding() - feesOutstanding) * 1530 / 10000;

            balances[this] -= _value;

            balances[msg.sender] -= _value;

            emit Transfer(msg.sender, _to, _value);

            msg.sender.transfer(_value * balance / (balance - feesOutstanding));

        } else {

            balances[msg.sender] -= _value;

            balances[_to] += _value;

            emit Transfer(msg.sender, _to, _value);
        }

        return true;
    }
    function checkState() private {

        if (now < endTime()) {

            if (!state.extended() && !state.waiting()) {

                if (tier() == 10) {

                    state.setExtended();
                    feesOutstanding = feesOutstanding;
                    emit EventFeesOutstanding(feesOutstanding);
                } else {

                    state.setWaiting();
                    feesOutstanding = remainingToSwap;
                    emit EventFeesOutstanding(feesOutstanding);
                }
            }
        } else {

            if (state.waiting()) {

                state.setPay();
                feesOutstanding = payments;
                emit EventFeesOutstanding(feesOutstanding);
            } else if (tier() == 10) {

                state.setPayout();
                feesOutstanding = payouts;
                emit EventFeesOutstanding(feesOutstanding);
            } else {

                state.setBalance();
                feesOutstanding = balance;
                emit EventFeesOutstanding(feesOutstanding);
            }
        }
    }
    function currentTier() public view returns (uint256 _currentTier) {

    	if (tier == 10) return 10;
    	return tier + 1;
    }
    function allowance(address _owner, address _spender) external view returns (uint256 remaining) {
    	return allowed[_owner][_spender];
    }
    function leftInTier() public view returns (uint256 _leftInTier) {
    	if (tier == 10) return 0;
    	return tiers[tier] - submitted;
    }
    function payRate() public view returns (uint256 _payRate) {
    	return payRate_;
    }
}


// dropped 2 malformed fragment(s) from the model output
