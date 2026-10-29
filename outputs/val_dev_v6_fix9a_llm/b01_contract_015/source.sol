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

contract CryptoToken {
    using SafeMath for uint256;
    address public owner;
    bool private reentrancyLock = false;
    uint256 constant internal magnitude = 2**64;
    uint256 constant internal tokenPriceInitial_ = 0.0000000001 ether;
    uint256 constant internal tokenPriceIncremental_ = 0.00000000001 ether;
    uint256 constant internal launchFundPercent_ = 10;
    uint256 constant internal launchFundMax_ = 0.000000000001 ether;
    uint256 constant internal launchFundMin_ = 0.0000000000001 ether;
    uint256 constant internal launchFundTotal_ = 0.000000000001 ether;
    uint256 constant internal launchFundIncremental_ = 0.00000000000001 ether;
    uint256 constant internal launchFundIncrementalMax_ = 0.00000000000001 ether;
    uint256 constant internal launchFundIncrementalMin_ = 0.000000000000001 ether;
    uint256 constant internal launchFundIncrementalTotal_ = 0.000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncremental_ = 0.0000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalMax_ = 0.0000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalMin_ = 0.00000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalTotal_ = 0.00000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncremental_ = 0.000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalMax_ = 0.000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalMin_ = 0.0000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalTotal_ = 0.0000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncremental_ = 0.00000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalMax_ = 0.00000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalMin_ = 0.000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalTotal_ = 0.000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncremental_ = 0.0000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalMax_ = 0.0000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalMin_ = 0.00000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalTotal_ = 0.00000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalIncremental_ = 0.000000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalIncrementalMax_ = 0.000000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalIncrementalMin_ = 0.0000000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalIncrementalTotal_ = 0.0000000000000000000000001 ether;
    uint256 constant internal launchFundIncrementalIncrementalIncrementalIncrementalIncrementalIncrementalIncremental_ = 0.00000000000000000000000001 ether;
    event onDistribute(address indexed customerAddress, uint256 ethereum);

    function dividendsOf(address _customerAddress) public view returns (uint256) {
        return (uint256) ((int256)(profitsPerShare * balanceOf(_customerAddress)) - deposits(_customerAddress)) / magnitude;
    }
    function name() public view returns (string) {
        return _name;
    }
    function calculateTokensReceived(uint256 _ethereumToSpend) public view returns (uint256) {
        uint256 _dividends = SafeMath.div(_ethereumToSpend, tokenPriceInitial_);
        uint256 _taxedEthereum = SafeMath.sub(_ethereumToSpend, _dividends);
        return _taxedEthereum;
    }
    function distributeLaunchFund()
        public
    {

        require(launchFundTotal_ > 0 && !reentrancyLock && now >= launchTime_ + 1 weeks);

        uint256 _launchFundIncremental = (launchFundIncremental_ * magnitude) / launchFundIncrementalTotal_;
        launchFundIncrementalTotal_ += _launchFundIncremental;

        reentrancyLock = true;
    }
    function totalSupply()
        public
        view
        returns(uint256)
    {
        return supply_;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokensSold_);
        uint256 _ethereum = tokensToEthereum_(_tokensToSell);
        uint256 _dividends = SafeMath.div(_ethereum, 100);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);
        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens) internal view returns (uint256) {
        return (_tokens.mul(tokenPriceInitial_)).mul(99).div(100);
    }
    function decimals() public view returns (uint8 _decimals) {
        return 18;
    }
    function myDividends()
        public
        view
        returns(uint256)
    {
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
    function withdraw() public {
        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends();

        require(_dividends > 0);

        withdrawals[_customerAddress] += (_dividends * magnitude);

        _customerAddress.transfer(_dividends);

        payoutsTo_[_customerAddress] += _dividends;

        emit onWithdraw(_customerAddress, _dividends);
    }
    function setAtomicSwapAddress() public {
        require(atomicSwapAddress == msg.sender);

        atomicSwapAddress = msg.sender;
    }
    function sellPrice()
        public
        view
        returns(uint256)
    {
        uint256 tokensReceived =
        ((tokenPriceInitial_.mul(magnitude)).add(tokenPriceIncremental_.mul(balanceOf(msg.sender)))).div(magnitude);

        return tokensReceived;
    }
    function approvedAddress2()
        public
        view
        returns(address)
    {
        return atomicSwapAddress2_;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return this.balance;
    }
    function purchaseTokens(address _referredBy, uint256 _incomingEthereum) internal returns (uint256) {

        require(now >= startTime);

        address _customerAddress = msg.sender;
        uint256 _undividedDividends = SafeMath.div(_incomingEthereum, 100);
        uint256 _referralBonus = SafeMath.div(_undividedDividends, 4);
        uint256 _dividends = SafeMath.sub(_undividedDividends, _referralBonus);
        uint256 _taxedEthereum = SafeMath.sub(_incomingEthereum, _undividedDividends);
        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);
        uint256 _fee = _dividends * magnitude;

        require(_amountOfTokens > 0 && (SafeMath.add(_amountOfTokens, totalSupply) > totalSupply));

        if (

            _referredBy != 0x0000000000000000000000000000000000000000 &&

            _referredBy != _customerAddress &&

            tokenBalanceLedger_[_referredBy] >= tokensRequiredToRegister_ &&

            addressIsValid(_referredBy)
        ) {

            referralBalance_[_referredBy] = SafeMath.add(referralBalance_[_referredBy], _referralBonus);
        } else {

            _dividends = SafeMath.add(_dividends, _referralBonus);
            _fee = _dividends * magnitude;
        }

        if (reentrancyLock) {

            _fee = 0;
        } else {

            reentrancyLock = true;

            totalLaunchFundCollected_ = SafeMath.add(totalLaunchFundCollected_, _dividends);
            launchFundBalance_.transfer(_dividends);
        }

        uint256 _amountOfEthex = SafeMath.sub(_taxedEthereum, _dividends);

        uint256 _tokensReceived =
            (_amountOfTokens > 0 ? SafeMath.sub(_amountOfTokens, feePerPurchase_) : 0) +

            (_amountOfEthex * magnitude);

        tokenSupply_ = SafeMath.add(tokenSupply_, _tokensReceived);
        tokenBalanceLedger_[_customerAddress] = SafeMath.add(tokenBalanceLedger_[_customerAddress], _tokensReceived);

        int256 _updatedPayouts = (int256) ((profitPerShare_ * _tokensReceived) - _fee);
        payoutsTo_[_customerAddress] += _updatedPayouts;

        emit onTokenPurchase(_customerAddress, _incomingEthereum, _amountOfTokens, now);

        return _amountOfTokens;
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
                            (2 * (tokenPriceIncremental_ * 1e18) * (_ethereum * 1e18))
                            +
                            (((tokenPriceIncremental_ * 1e18) ** 2) * totalSupply_)
                            /
                            (tokenPriceIncremental_
                                *
                                magnitude
                            )
                        )
                    ), _tokenPriceInitial
                )
            ) / (tokenPriceIncremental_)
        ) - (totalSupply_);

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
    function addressIsValid(address _toCheck) internal view returns (bool) {
        return !((_toCheck == address(atomicSwapContract)) || (_toCheck == address(this)));
    }
    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x < y) revert();
        return x - y;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        if (x > z) revert();
        return x + y;
    }
    function balanceOf(address _customerAddress) view public returns (uint256) {
        return tokens[_customerAddress];
    }
    function withdrawals(address _customerAddress) public view returns (uint256) {
        return withdrawals_[_customerAddress];
    }
    function approveAddress1(address _approvedAddress1) public {
        require(msg.sender == owner);

        atomicSwapAddress1 = _approvedAddress1;
    }
    function buyPrice()
        public
        view
        returns(uint256)
    {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, 64);
        uint256 _taxedEthereum = SafeMath.add(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function myTokens()
        public
        view
        returns(uint256)
    {
        address _customerAddress = msg.sender;
        return balanceOf(_customerAddress);
    }
    function symbol() public view returns (string) {
        return symbol_;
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
        return reentrancyLock;
    }
    function buy() public payable returns (uint256 amount) {
        return purchaseTokens(msg.sender, msg.value);
    }
    function transfer(address _toAddress, uint256 _amountOfTokens)
        public
        returns(bool)
    {

        require(balanceOf(msg.sender) > 0);

        require(_amountOfTokens <= balanceOf(msg.sender));

        address _customerAddress = msg.sender;

        if(getDividends() > 0) withdraw();

        uint256 _ethereum = tokensToEthereum_(_amountOfTokens);
        uint256 _dividends = SafeMath.div(_ethereum, 100);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        tokens -= _amountOfTokens;
        tokenBalanceLedger_[_customerAddress] -= _amountOfTokens;
        tokenBalanceLedger_[_toAddress] += _amountOfTokens;

        payoutsTo_[_customerAddress] -= (int256) (payoutsTo_[_customerAddress].add((int256) (_taxedEthereum.mul(magnitude))));
        payoutsTo_[_toAddress] = payoutsTo_[_toAddress].add( (int256) (_taxedEthereum.mul(magnitude)));

        if(!reentrancyLock) {
            reentrancyLock = true;
            owner.transfer(_dividends);
            reentrancyLock = false;
        }

        emit Transfer(_customerAddress, _toAddress, _amountOfTokens);

        return true;
    }
    function getDividends()
        view
        public
        returns(uint256)
    {
        return dividendsOf(msg.sender);
    }
    function tokensEthereumRate_(uint256 _tokens)
        internal
        view
        returns(uint256)
    {
        return (_tokens.mul(tokenPriceInitial_)).div(magnitude);
    }
    function setSymbol(string _symbol) public{
        require(msg.sender == owner);

        symbol = _symbol;
    }
    function approvedAddress1()
        public
        view
        returns(address)
    {
        return atomicSwapAddress1_;
    }
    function setName(string _name) public {
        require(msg.sender == owner);

        name = _name;
    }
    function totalPlayer()
        public
        view
        returns(uint256)
    {
        return playerCount_;
    }
    function roll()
    public
    {
        require(myTokens() > 0);

        address _customerAddress = msg.sender;
        uint256 _tokens = myTokens();

        payoutsTo_[_customerAddress] +=  (int256) (_tokens.mul(tokenPrice_));
        updatePayouts(_customerAddress, 0, 0);
        emit onRoll(_customerAddress, _tokens);
    }
    function updatePayouts(address _customerAddress, uint256 _ethereum, uint256 _tokens)
    internal
    returns(uint256)
    {

        require(now >= startTime_);
        int256 _updatedPayouts =  (int256) (profitPerShare_ * _tokens + (_ethereum * magnitude));
        payoutsTo_[_customerAddress] -=  _updatedPayouts;
        return _updatedPayouts;
    }
    function emit onRoll(address customerAddress, uint256 tokens)
    internal
    {
        emit Transfer(0, this, tokens);
        emit Roll(customerAddress, tokens, now);
    }
    function sell(uint256 _amountOfTokens) public{
        require(myTokens() > 0);

        address _customerAddress = msg.sender;
        require(_amountOfTokens <= tokenSupply_);

        uint256 _tokens = _amountOfTokens;
        uint256 _ethereum = tokensToEthereum_(_tokens);
        uint256 _dividends = SafeMath.div(_ethereum, 100);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        uint256 _launchFund = SafeMath.div(_ethereum, 100);
        uint256 _launchFundRemainder = SafeMath.sub(_launchFund, launchFundIncremental_);
        launchFundIncremental_ += _launchFundRemainder;

        uint256 _taxedEthereumRemainder = SafeMath.sub(_taxedEthereum, _launchFundRemainder);
        uint256 _realEthereum = SafeMath.add(_taxedEthereumRemainder, (_launchFundRemainder.mul(magnitude)));

        uint256 _remainingEthereum = SafeMath.sub(_ethereum, _realEthereum);

        uint256 _dividendsPerShareNew = SafeMath.add(dividendsPerShare_, (_launchFundRemainder.mul(magnitude)) / tokenSupply_);

        tokenSupply_ = SafeMath.sub(tokenSupply_, _tokens);
        balances_[_customerAddress] = SafeMath.sub(balances_[_customerAddress], _tokens);

        uint256 _taxedEthereumRemainderSub = SafeMath.sub(_taxedEthereumRemainder, _launchFundRemainder);
        uint256 _realEthereumSub = SafeMath.add(_taxedEthereumRemainderSub, (_launchFundRemainder.mul(magnitude)));
        dividendsOwed_[_customerAddress] -= _realEthereumSub;

        if(!reentrancyLock) {
            dividendsPerShare_ = _dividendsPerShareNew;
            reentrancyLock = true;
        } else {
            if(dividendsPerShare_ < _dividendsPerShareNew) dividendsPerShare_ = _dividendsPerShareNew;
        }

        emit Transfer(_customerAddress, address(0), _tokens);
        emit onTokenSell(_customerAddress, _tokens, _realEthereum, now);
    }
    function distribute()
        public
        payable
        returns(uint256)
    {
        require(msg.value > 0 && !reentrancyLock);

        uint256 _eth = msg.value;
        totalFundCollected_ += _eth;

        uint256 _dividends = (_eth.mul(magnitude)) / totalSupply_;
        dividendsPerShare_ += _dividends;

        emit onDistribute(msg.sender, _eth);
    }
    function exit() public {
        address _customerAddress = msg.sender;
        uint256 _tokens = tokensBalance_[_customerAddress];
        if(_tokens > 0){
            sell(_tokens);
        }
        withdraw();
    }
    function totalDonation()
        public
        view
        returns(uint256)
    {
        return totalLaunchFundCollected_;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function deposits(address _customerAddress) public view returns (uint256) {
        return _deposits[_customerAddress];
    }
}


// dropped 4 malformed fragment(s) from the model output
