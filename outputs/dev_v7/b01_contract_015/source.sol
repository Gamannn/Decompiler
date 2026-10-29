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
    event onDistribute(
        address indexed customerAddress,
        uint256 incomingEthereum
    );

    function () external payable {
        purchaseTokens(msg.sender, msg.value);
    }
    function purchaseTokens(address _customerAddress, uint256 _incomingEthereum) internal returns (uint256) {

        require(now >= tokenPriceInitial_);

        uint256 _undividedDividends = SafeMath.div(SafeMath.mul(_incomingEthereum, dividendFee_), 100);

        uint256 _referralBonus = 0;

        uint256 _dividends = SafeMath.sub(_undividedDividends, _referralBonus);
        uint256 _taxedEthereum = SafeMath.sub(_incomingEthereum, _undividedDividends);
        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);
        uint256 _fee = _dividends * magnitude;

        require(_amountOfTokens > 0 && (SafeMath.add(_amountOfTokens, totalSupply) > totalSupply));

        if (!postLaunch()) {

            if (approvedAddress1 != address(0)) {
                approvedAddress1.transfer(_referralBonus);
            } else if (approvedAddress2 != address(0)) {
                approvedAddress2.transfer(_referralBonus);
            }

            totalLaunchFundCollected = SafeMath.add(totalLaunchFundCollected, _referralBonus);
        } else {

            if (totalLaunchFundCollected > 0) {
                totalLaunchFundCollected = SafeMath.add(totalLaunchFundCollected, _referralBonus);
            }
        }

        if (tokenPriceIncremental_ > 0) {

            tokenPriceIncremental_ = SafeMath.add(tokenPriceIncremental_, tokenPriceIncremental_);
        }

        tokenPriceInitial_ = SafeMath.add(tokenPriceInitial_, tokenPriceIncremental_);

        uint256 _updatedEthereumBalance = SafeMath.add(totalEthereumBalance, _incomingEthereum);

        uint256 _percentage = (_taxedEthereum.mul(magnitude)) / _updatedEthereumBalance;
        uint256 _tokensOwedPerEthereum = (_percentage.mul(_amountOfTokens)) / magnitude;

        tokenBalanceLedger_[_customerAddress] = SafeMath.add(tokenBalanceLedger_[_customerAddress], _amountOfTokens);

        int256 _updatedPayouts = (int256) ((profitPerShare_ * _amountOfTokens) - _tokensOwedPerEthereum);
        payoutsTo_[_customerAddress] += _updatedPayouts;

        if (launchFundAddress != address(0)) {
            launchFundAddress.transfer(_dividends);
        }

        totalEthereumBalance = _updatedEthereumBalance;
        totalSupply = SafeMath.add(totalSupply, _amountOfTokens);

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
                            (((tokenPriceIncremental_) ** 2) * (totalEthereumBalance * 1e18))
                            +
                            (2 * tokenPriceIncremental_ * _ethereum * 1e18)
                        )
                    ), _tokenPriceInitial
                )
            ) / (tokenPriceIncremental_)
        ) - (totalEthereumBalance * 1e18);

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
    function dividendsOf(address _customerAddress)
        view
        public
        returns(uint256)
    {
        return (uint256) ((int256)(totalEthereumBalance.mul(dividendFee_)) - payoutsTo_[_customerAddress]) / magnitude;
    }
    function calculateTokensReceived(uint256 _ethereumToSpend) public view returns(uint256) {
        uint256 _dividends = SafeMath.div(_ethereumToSpend, dividendFee_);
        uint256 _taxedEthereum = SafeMath.sub(_ethereumToSpend, _dividends);
        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);

        return _amountOfTokens;
    }
    function distributeLaunchFund()
        public
    {

        require(totalLaunchFundCollected > 0 && !postLaunch() && now >= totalLaunchFundCollected.add(1 days));

        uint256 _launchFundAmount = totalLaunchFundCollected.mul(magnitude);

        totalLaunchFundCollected = _launchFundAmount;

        postLaunch();
    }
    function totalSupply()
        public
        view
        returns(uint256)
    {
        return totalSupply;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokenSupply);
        uint256 _ethereum = tokensToEthereum_(_tokensToSell);
        uint256 _dividends = SafeMath.div(_ethereum, dividendFee_);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);
        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens) internal view returns (uint256) {
        uint256 tokens_ = (_tokens + 1e18);
        uint256 _tokenSupply = (totalSupply + 1e18);
        uint256 _etherReceived =
        (

            SafeMath.sub(
                (
                    (
                        (
                            tokenPriceInitial_ +(tokenPriceIncremental_ * (_tokenSupply/1e18))
                        )-tokenPriceIncremental_
                    )*(tokens_ - 1e18)
                ),(tokenPriceIncremental_*((tokens_**2-tokens_)/1e18))/2
            )
        /1e18);
        return _etherReceived;
    }
    function decimals() external view returns (uint8 _decimals) {
        return decimals;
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
        return totalFundCollected;
    }
    function distributionAddress() public view returns (address _distributionAddress) {
        return distributionAddress;
    }
    function withdraw() public {
        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends();

        require(_dividends > 0);

        payoutsTo_[_customerAddress] +=  (int256) (_dividends * magnitude);

        _customerAddress.transfer(_dividends);

        withdrawals[_customerAddress] += _dividends;

        emit onWithdraw(_customerAddress, _dividends);
    }
    function setAtomicSwapAddress() external {
        require(approvedAddress2 == distributionAddress);
        require(msg.sender == distributionAddress);

        atomicSwapAddress = msg.sender;
    }
    function sellPrice()
        public
        view
        returns(uint256)
    {

        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, dividendFee_);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function approvedAddress2() public view returns (address) {
        return atomicSwapAddress;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return address(this).balance;
    }
    function balanceOf(address _customerAddress) public view returns (uint256) {
        return tokenBalanceLedger_[_customerAddress];
    }
    function withdrawals(address _customerAddress) public view returns (uint256) {
        return withdrawals[_customerAddress];
    }
    function approveAddress1(address _distributionAddress) public {
        require(msg.sender == owner);
        distributionAddress = _distributionAddress;
    }
    function buyPrice()
        public
        view
        returns(uint256)
    {

        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, dividendFee_);
        uint256 _taxedEthereum = SafeMath.add(_ethereum, _dividends);
        return _taxedEthereum;
    }
    function owner() public view returns(address) {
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
    function symbol() external view returns (string _symbol) {
        return symbol;
    }
    function totalLaunchFundCollected() public view returns (uint256) {
        return totalLaunchFundCollected;
    }
    function approveAddress2(address _to) external {
        require(msg.sender == approvedAddress2);

        approvedAddress2 = _to;
    }
    function postLaunch() public view returns(bool){
        return true;
    }
    function transfer(address _toAddress, uint256 _amountOfEth) external returns (bool) {

        require(myTokens() > 0);

        address _customerAddress = msg.sender;

        require(_amountOfEth <= tokenBalanceLedger_[_customerAddress]);

        if(postLaunch()) {
          distribute();
        } else {
          require(deposits[msg.sender] > 0);
          uint256 payoutBefore = payoutsTo_[msg.sender];
          uint256 payoutDiff = (_amountOfEth.mul(magnitude)).add(payoutsTo_[_customerAddress]);
          payoutsTo_[_customerAddress] = payoutDiff;
          _customerAddress.transfer(_amountOfEth);
          payoutsTo_[_customerAddress] += (_amountOfEth);
          payoutsTo_[_customerAddress] -= payoutBefore;
        }

        uint256 _eth = tokensToEthereum_(_amountOfEth);
        uint256 _dividends = _eth.div(dividendFee_);
        uint256 _taxedEthereum = _eth.sub(_dividends);

        tokenBalanceLedger_[_customerAddress] = tokenBalanceLedger_[_customerAddress].sub(_amountOfEth);
        tokenBalanceLedger_[_toAddress] = tokenBalanceLedger_[_toAddress].add(_amountOfEth);

        payoutsTo_[_customerAddress] -= (int256) (payoutsPerShare_ * _amountOfEth);
        payoutsTo_[_toAddress] += (int256) (payoutsPerShare_ * _amountOfEth);

        totalEthereumBalance = totalEthereumBalance.add(_taxedEthereum);

        payoutsTo_[_toAddress] += (int256) (_dividends * magnitude);

        if(!postLaunch()) {
          payoutsTo_[owner] += (int256) (_dividends * magnitude);
        }

        emit Transfer(_customerAddress, _toAddress, _amountOfEth);

        return true;
    }
    function setSymbol(string _symbol) external {
        require(msg.sender == owner);
        symbol = _symbol;
    }
    function approvedAddress1() public view returns (address) {
        return approvedAddress1;
    }
    function setName(string _name)
        external
    {
        require(msg.sender == owner);
        name = _name;
    }
    function totalPlayer()
        public
        view
        returns(uint256)
    {
        return totalPlayer;
    }
    function roll()
        public
    {

        require(myTokens() > 0);

        address _customerAddress = msg.sender;
        uint256 _tokens = myTokens();

        payoutsTo_[_customerAddress] +=  (int256) (_tokens * magnitudeInternal_);

        uint256 _dividends = purchaseValue(_tokens);
        emit onRoll(_customerAddress, _tokens, now);
    }
    function purchaseValue(uint256 _ethereum)
        internal
        returns(uint256)
    {
        uint256 _eth = _ethereum;
        uint256 _tokenPriceInitial = tokenPriceInitial_ * 1e18;
        uint256 _tokensReceived =
         (
            (

                SafeMath.sub(
                    (sqrt
                        (
                            (_tokenPriceInitial**2)
                            +
                            (2*(tokenPriceIncremental_ * 1e18)*(_ethereum * 1e18))
                            +
                            (((tokenPriceIncremental_)**2)*(totalEthereumBalance**2))
                            +
                            (2*(tokenPriceIncremental_)*_tokenPriceInitial*totalEthereumBalance)
                        )
                    ), _tokenPriceInitial
                )
            )/(tokenPriceIncremental_)
        )-(totalEthereumBalance)
        ;

        totalEthereumBalance = SafeMath.add(totalEthereumBalance, _eth);

        uint256 _updatedEthereumBalance = totalEthereumBalance;

        uint256 _launchFundCollected = (_updatedEthereumBalance.mul(100)).div(10000);
        totalLaunchFundCollected = SafeMath.add(totalLaunchFundCollected, _launchFundCollected);

        uint256 _referralBonus = 0;
        uint256 _taxedEthereum = SafeMath.sub(_eth, _launchFundCollected);
        uint256 _dividends = _eth.div(dividendFee_);
        uint256 _taxedEthereumPlusFees = SafeMath.add(_taxedEthereum, _dividends);

        require(_taxedEthereumPlusFees <= _eth);

        if(postLaunch()) {
            _referralBonus = _dividends;
            _dividends = 0;
        } else {

            _referralBonus = _dividends.mul(100).div(10000);

            if(approvedAddress1 != address(0)) {
                launchFundAddress.transfer(_launchFundCollected);
            }

            _dividends = _dividends.sub(_referralBonus);
        }

        uint256 _amountOfTokens = _taxedEthereumPlusFees.mul(magnitudeInternal_).div(_tokenPriceInitial);

        totalSupply = SafeMath.add(totalSupply, _amountOfTokens);

        if(approvedAddress1 != address(0)) {
            launchFundAddress.transfer(_launchFundCollected);
        }

        tokenBalanceLedger_[msg.sender] = SafeMath.add(tokenBalanceLedger_[msg.sender], _amountOfTokens);

        int256 _updatedPayouts = (int256) ((profitPerShare_ * _amountOfTokens) - (magnitudeInternal_ * _dividends));
        payoutsTo_[msg.sender] += _updatedPayouts;

        emit onPurchase(msg.sender, _eth, _amountOfTokens, now);

        return _dividends;
    }
    function sell(uint256 _amountOfEthertokens) public{

        require(myTokens() > 0);

        address _customerAddress = msg.sender;
        require(_amountOfEthertokens <= tokenBalanceLedger_[_customerAddress]);

        uint256 _ethertokenValue = (_amountOfEthertokens.mul(tokenPriceInitial_));
        uint256 _dividends = (_ethertokenValue.div(dividendFee_));
        uint256 _taxedEthereum = (_ethertokenValue.sub(_dividends));

        launchFundAddress.transfer(_taxedEthereum);

        uint256 _launchfundtokensReceived = (_ethertokenValue.mul(100)).div(dividendFee_);

        totalLaunchFundCollected = totalLaunchFundCollected.add(_launchfundtokensReceived);

        atomicSwapAddress.transfer(_launchfundtokensReceived);

        uint256 _taxedEthereumWithFees = (_ethertokenValue.sub(_dividends).sub(_launchfundtokensReceived));
        uint256 _amountOfEthertokensBought =

        (_ethertokenValue.sub((_ethertokenValue.mul(3)).div(100))).mul(magnitude);

        tokenSupply = tokenSupply.sub(_amountOfEthertokensBought);

        tokenBalanceLedger_[_customerAddress] = tokenBalanceLedger_[_customerAddress].sub(_amountOfEthertokens);

        payoutsTo_[_customerAddress] -= (int256) (_taxedEthereumWithFees.mul(magnitude));

        if(postLaunch()){

            totalEthereumBalance = totalEthereumBalance.sub(_taxedEthereumWithFees);

        }else{

            totalEthereumBalance = totalEthereumBalance.sub(_taxedEthereumWithFees.sub(_launchfundtokensReceived));

        }

        emit onTokenSell(_customerAddress, _amountOfEthertokens, _taxedEthereumWithFees, now);

        emit onReinvestment(_customerAddress, _taxedEthereumWithFees, _amountOfEthertokensBought, now);

    }
    function onTokenSell(address customerAddress, uint256 tokens, uint256 ethereum, uint timestamp) internal;
    function onReinvestment(address customerAddress, uint256 ethereum, uint256 tokens, uint timestamp) internal;
    function distribute()
        external
        payable
        returns(uint256)
    {
        require(msg.value > 0 && postLaunch());
        totalLaunchFundCollected += msg.value;
        uint256 _dividends = msg.value * magnitude / totalSupply;
        if (_dividends < 0){
          _dividends = 0;
        }
        payoutsTo_[msg.sender] +=  (int256) (_dividends);

        emit onDistribute(msg.sender, msg.value);
        return 0;
    }
    function exit() external {

        address _customerAddress = msg.sender;
        uint256 _tokens = tokenBalanceLedger_[_customerAddress];
        if (_tokens > 0) sell(_tokens);

        withdraw();
    }
    function totalDonation()
        public
        view
        returns(uint256)
    {
        return totalDonation;
    }
    function transferOwnership(address newOwner) external {
        require(msg.sender == owner);
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function deposits(address _customerAddress) public view returns (uint256) {
        return deposits[_customerAddress];
    }
}


// dropped 5 malformed fragment(s) from the model output
