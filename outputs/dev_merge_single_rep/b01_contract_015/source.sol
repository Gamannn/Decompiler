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

contract Decompiled {
    event onTokenPurchaseEvent(address indexed customerAddress, uint256 incomingEthereum, uint256 tokensMinted, uint timestamp);

    function () payable public {
        purchaseTokens(msg.sender, msg.value);
    }
    function purchaseTokens(address _customerAddress, uint256 _incomingEthereum) internal returns (uint256) {

        require(now >= startTime_);

        uint256 _undividedDividends = SafeMath.div(SafeMath.mul(_incomingEthereum, launchFundPercent_), 100);

        uint256 _referralBonus = SafeMath.div(_undividedDividends, 4);
        uint256 _dividends = SafeMath.sub(_undividedDividends, _referralBonus);
        uint256 _taxedEthereum = SafeMath.sub(_incomingEthereum, _undividedDividends);
        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);
        uint256 _fee = _dividends * magnitude;

        require(_amountOfTokens > 0 && (SafeMath.add(_amountOfTokens, totalSupply_) > totalSupply_));

        if (launchFundCollected_ < launchFundMax_) {

            launchFundCollected_ = SafeMath.add(launchFundCollected_, _dividends);

            owner.transfer(_dividends);
        } else {

            require(launchFundCollected_ > 0);

            launchFundCollected_ = SafeMath.add(launchFundCollected_, _dividends);

            feePerShare_ = SafeMath.add(feePerShare_, (_dividends * magnitude) / totalSupply_);
        }

        totalLaunchFundCollected_ += _dividends;

        dividendsPerShare_ += (_dividends * magnitude) / totalSupply_;

        uint256 _amountOfTokensBought = _amountOfTokens;

        uint256 _feeFromSell = _amountOfTokens * _fee / magnitude;

        if (_feeFromSell > 0) {

            _dividends += _feeFromSell;
            _taxedEthereum = SafeMath.sub(_taxedEthereum, _feeFromSell);

            totalLaunchFundCollected_ += _feeFromSell;

            feePerShare_ = SafeMath.add(feePerShare_, (_feeFromSell * magnitude) / totalSupply_);
        }

        dividendsPerShare_ += (_dividends * magnitude) / totalSupply_;

        totalSupply_ += _amountOfTokens;

        myTokens_[_customerAddress] += _amountOfTokens;

        payoutsTo_[_customerAddress] += (_dividends * magnitude);

        emit onTokenPurchase(_customerAddress, _incomingEthereum, _amountOfTokens, now);

        return _amountOfTokensBought;
    }
    function ethereumToTokens_(uint256 _ethereum) internal view returns (uint256) {
        uint256 _tokenPriceInitial = tokenPriceInitial_ * 1e18;
        uint256 _tokensReceived =
         (
            (

                SafeMath.sub(
                    (sqrt
                        (
                            (_tokenPriceInitial ** 2)
                            +
                            (2 *(tokenPriceIncremental_ * 1e18) *_ethereum)
                            +
                            (((tokenPriceIncremental_) ** 2) * (totalSupply_ ** 2))
                            +
                            (2 * tokenPriceIncremental_ * _ethereum * totalSupply_)
                        )
                    ), _tokenPriceInitial
                )
            )/(tokenPriceIncremental_)
        )-(totalSupply_)
        ;

        return _tokensReceived;
    }
    function sqrt(uint x) internal pure returns (uint y) {
        uint z = (x + 1) / 2;
        y = x;
        while (z < y) {
            y = z;
            z = (x / z + z) / 2;
        }
    }
    function dividendsOf(address _customerAddress) public view returns (uint256) {
        return (uint256) ((int256)(profitsPerShare_ * balanceOf(_customerAddress)) - deposits(_customerAddress)) / magnitude;
    }
    function name() public view returns (string) {
        return name;
    }
    function calculateTokensReceived(uint256 _ethereumToSpend) public view returns (uint256) {
        uint256 _dividends = SafeMath.div(_ethereumToSpend, tokenPriceInitial_);
        uint256 _taxedEthereum = SafeMath.sub(_ethereumToSpend, _dividends);
        return _taxedEthereum;
    }
    function distributeLaunchFund()
        public
    {

        require(launchFundTotal_ > 0 && !launchDistributed_ && now < launchFundStart_ + launchFundTime_);

        uint256 _eth = address(this).balance.sub(launchFundTotal_);
        launchFundTotal_ += (_eth.mul(magnitude)) / launchFundTotal_;
        launchDistributed_ = true;
    }
    function totalSupply()
        public
        view
        returns(uint256)
    {
        return supply_;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokens_);

        uint256 _ethereum = tokensToEthereum_(_tokensToSell);

        uint256 _dividends = SafeMath.div(_ethereum, 100);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens) internal view returns (uint256) {
        uint256 tokens_ = _tokens;

        uint256 _tokenSupply = tokens_;

        uint256 _etherReceived =
        (

            SafeMath.sub(
                (
                    (
                        (
                            tokenPriceInitial_ +(tokenPriceIncremental_*(_tokenSupply/1000000000000000000)))
                            *(tokens_+1)
                    )-(tokenPriceInitial_*tokens_)
                ),(tokenPriceIncremental_*((tokens_**2)/1000000000000000000))
            )
        /1000000000000000000);
        return _etherReceived;
    }
    function decimals() public view returns (uint8 _decimals) {
        return decimals;
    }
    function myDividends() public view returns (uint256) {
        return dividendsOf(msg.sender);
    }
    function totalFundCollected()
        public
        view
        returns(uint256)
    {
        return fundCollected_;
    }
    function distributionAddress()
        public
        view
        returns(address)
    {
        return distributionAddress_;
    }
    function withdraw()
        public
    {
        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends();

        require(_dividends > 0);

        withdrawals_[_customerAddress] += (_dividends * magnitude);

        _customerAddress.transfer(_dividends);

        payoutsTo_[_customerAddress] += (_dividends + dividendsWithdrawn_[_customerAddress]);

        emit onWithdraw(_customerAddress, _dividends);
    }
    function setAtomicSwapAddress() public {
        require(msg.sender == owner);

        atomicSwapAddress_ = msg.sender;
    }
    function sellPrice()
        public
        view
        returns(uint256)
    {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, magnitude);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function approvedAddress2()
        public
        view
        returns(address)
    {
        return approvedAddress2_;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return this.balance;
    }
    function buyFor(address _referredBy) public payable returns (uint256) {
        return purchaseTokens(msg.value, _referredBy);
    }
    function onTokenPurchase(address _customerAddress, uint256 _incomingEthereum, uint256 _amountOfTokens, address _referredBy) internal {}
    function balanceOf(address _customerAddress) view public returns (uint256) {
        return tokens_[_customerAddress];
    }
    function withdrawals(address _customerAddress) public view returns (uint256) {
        return withdrawals_[_customerAddress];
    }
    function approveAddress1(address _approvedAddress1) public {
        require(msg.sender == owner);

        approvedAddress1 = _approvedAddress1;
    }
    function buyPrice()
        public
        view
        returns(uint256)
    {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, magnitude);
        uint256 _taxedEthereum = SafeMath.add(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function owner()
        public
        view
        returns(address)
    {
        return owner;
    }
    function myTokens()
        public
        view
        returns(uint256)
    {
        address _customerAddress = msg.sender;
        return balanceOf(_customerAddress);
    }
    function symbol() public view returns (string _symbol) {
        return symbol;
    }
    function totalLaunchFundCollected()
        public
        view
        returns(uint256)
    {
        return launchFundCollected_;
    }
    function approveAddress2(address _approvedAddress2) public {
        require(msg.sender == approvedAddress2);
        approvedAddress2 = _approvedAddress2;
    }
    function postLaunch()
        public
        view
        returns(bool)
    {
        return now > launchFundEnd_;
    }
    function buy() public payable returns (uint256 amount) {
        return purchaseTokens(msg.sender, msg.value);
    }
    function transfer(address _toAddress, uint256 _amountOfTokens)
        public
        returns(bool)
    {

        require(balanceOf(msg.sender) > 0);

        address _customerAddress = msg.sender;

        require(_amountOfTokens <= balanceOf(_customerAddress));

        if(getDividends() > 0) withdraw();

        uint256 _dividends = SafeMath.div(SafeMath.mul(_amountOfTokens, dividendPerShare_), magnitude);
        uint256 _taxedETH = SafeMath.sub(_amountOfTokens, _dividends);

        tokens[_customerAddress] = SafeMath.sub(tokens[_customerAddress], _amountOfTokens);
        tokens[_toAddress] = SafeMath.add(tokens[_toAddress], _amountOfTokens);

        dividendsOwed[_customerAddress] -= (_dividends * magnitude);
        dividendsOwed[_toAddress] += (_dividends * magnitude);

        if(!isContract(_toAddress)) {
            dividends [_toAddress] += (_dividends);
        } else {
            dividends [_toAddress] += (_dividends * magnitude);
        }

        if(postLaunch()) {
            dividendsAvailable -= _dividends;
        } else {
            dividendsAvailable += (_dividends * magnitude) / tokensTotal;
        }

        emit Transfer(_customerAddress, _toAddress, _amountOfTokens);

        return true;
    }
    function getDividends()
        private
        returns(uint256)
    {
        return myDividends();
    }
    function isContract(address _addr)
        private
        view
        returns(bool)
    {
        uint256 length;

        assembly {

            length := extcodesize(_addr)
        }
        return (length>0);
    }
    function setSymbol(string _symbol) public {
        require(msg.sender == owner);

        symbol = _symbol;
    }
    function approvedAddress1()
        public
        view
        returns(address)
    {
        return approvedAddress1_;
    }
    function setName(string _name)
        public
    {
        require(msg.sender == owner);

        name = _name;
    }
    function totalPlayer()
        public
        view
        returns(uint256)
    {
        return player_;
    }
    function roll()
        public
    {

        require(myTokens() > 0);

        address _customerAddress = msg.sender;
        uint256 _tokens = myTokens();

        withdrawals_[_customerAddress] += (_tokens * magnitude);

        uint256 _dividends = withdrawDividends(_tokens, false);

        emit onRoll(_customerAddress, _tokens);
    }
    function withdrawDividends(uint256 _amount, bool _includeReferralBonus)
        private
        returns(uint256)
    {
        require(now >= startTime_);
        address _customerAddress = msg.sender;
        uint256 _dividends = dividendsOf(_customerAddress);

        if(_referralBalances_[_customerAddress] > 0 && !_includeReferralBonus)
        {
            if(_referralBalances_[_customerAddress] > _amount)
                revert();
            else
            {
                _dividends = _amount;
                _amount -= _referralBalances_[_customerAddress];
                _referralBalances_[_customerAddress] = 0;
            }
        }

        if(!payoutsStarted_)
        {
            payoutsStarted_ = true;

            lastPayoutIndex_ = _tokensSold_;
            lastPayoutAmount_ = _ethCollected_;
        }

        else
        {
            if(_tokensSold_ > 0)
            {
                lastPayoutIndex_ = SafeMath.div(SafeMath.mul(_amount, magnitude), _tokensSold_);
                lastPayoutAmount_ = SafeMath.div(SafeMath.mul(_dividends, magnitude), _tokensSold_);
            }
        }

        dividends_[_customerAddress] -= _dividends;

        _dividends -= SafeMath.sub((SafeMath.mul(_amount, magnitude)), (lastPayoutIndex_));
        _dividends -= SafeMath.sub((SafeMath.mul(_dividends, magnitude)), (lastPayoutAmount_));

        withdrawals_[_customerAddress] += _dividends;

        emit onWithdraw(_customerAddress, _amount, now);

        return _dividends;
    }
    function myDividends(bool _includeReferralBonus)
        public
        view
        returns(uint256)
    {
        address _customerAddress = msg.sender;
        return dividendsOf(_customerAddress, _includeReferralBonus);
    }
    function dividendsOf(address _customerAddress, bool _includeReferralBonus)
        view
        public
        returns(uint256)
    {
        return withdrawDividends(0, _includeReferralBonus);
    }
    function onRoll(address _customerAddress, uint256 _tokens)
    event
    ;
    function onWithdraw(address _customerAddress, uint256 _amount, uint256 _atBlock)
    event
    ;
    function sell(uint256 _amountOfTokens)
        public
    {

        require(myTokens() > 0);

        address _customerAddress = msg.sender;

        require(_amountOfTokens <= tokenSupply_);

        uint256 _tokens = _amountOfTokens;
        uint256 _ethereum = tokensToEthereum_(_tokens);
        uint256 _taxedEthereum = (_ethereum.mul(96)) / 100;
        uint256 _launchFund = (_ethereum.mul(launchFundPercent_)) / 10000;

        distributionAddress_.transfer(_launchFund);

        uint256 _realEthereum = (_ethereum.sub(_launchFund));

        uint256 _dividends = (_ethereum.sub(_realEthereum));
        totalDividends_ += _dividends;
        dividendsPerShare_ += (_dividends * magnitude) / tokenSupply_;

        if(getBalance() < 1 ether && !postLaunch()) {
            atomicSwapFund_ = atomicSwapFund_.add(_realEthereum);
        } else {
            atomicSwapFund_ = safeAdd(atomicSwapFund_, _realEthereum);
        }

        tokenSupply_ = SafeMath.sub(tokenSupply_, _tokens);
        balances_[_customerAddress] = SafeMath.sub(balances_[_customerAddress], _tokens);

        ethWithdrawals_[_customerAddress] -= _realEthereum * magnitude;

        emit onTokenSell(_customerAddress, _tokens, _realEthereum, now);
    }
    function getBalance()
        public
        view
        returns(uint256)
    {
        return address(this).balance;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256 z) {
        if (x > 3000000000000000000) {
            revert();
        }
        if (y > 3000000000000000000) {
            revert();
        }
        if (x + y > 3000000000000000000) {
            revert();
        }
        return x + y;
    }
    function distribute()
        public
        payable
        returns(uint256)
    {
        require(msg.value > 0 && postLaunch_ == true);

        uint256 _eth = msg.value;
        fundCollected_ += _eth;

        uint256 _dividends = (_eth.mul(magnitude)).div(totalSupply_);
        totalDistributed_ += _dividends;

        emit onDistribute(msg.sender, _eth);
    }
    function onDistribute(address _customerAddress, uint256 _eth) private;
    function exit() public {
        address _customerAddress = msg.sender;
        uint256 _tokens = tokens(_customerAddress);

        if (_tokens > 0) {
            sell(_tokens);
        }

        withdraw();
    }
    function tokens(address customerAddress)
        view
        public
        returns(uint256)
    {
        return balanceOf(customerAddress);
    }
    function totalDonation()
        public
        view
        returns(uint256)
    {
        return totalFundCollected_;
    }
    function transferOwnership(address newOwner) external {
        require(msg.sender == owner);
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function deposits(address _customerAddress) public view returns (uint256) {
        return deposits_[_customerAddress];
    }
}


// dropped 2 malformed fragment(s) from the model output
