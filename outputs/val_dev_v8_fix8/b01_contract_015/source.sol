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

contract AtomicSwap {
    using SafeMath for uint256;
    address public owner;
    uint256 constant tokenPrice = 0.001 ether;
    uint256 constant launchFundPrice = 0.0001 ether;
    uint256 constant launchFundThreshold = 1 ether;
    uint256 constant launchFundMax = 10 ether;
    uint256 constant launchFundMin = 0.1 ether;
    uint256 constant launchFundTotal = 1000000000000000000000000000;
    uint256 constant launchFundRatio = 10;
    uint256 constant launchFundFee = 0.00001 ether;
    uint256 constant launchFundFeeRatio = 10000;
    uint256 constant launchFundFeeMax = 0.0001 ether;
    uint256 constant launchFundFeeMin = 0.00001 ether;
    uint256 constant launchFundFeeRatioMax = 100000;
    uint256 constant launchFundFeeRatioMin = 10000;
    uint256 constant launchFundFeeRatioDefault = 5000;
    uint256 constant launchFundFeeRatioDefaultMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimit = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMax = 10000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMin = 1000;
    uint256 constant launchFundFeeRatioDefaultMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimitMaxLimit = 5000;
    uint256 constant launchFundFeeRatioDefaultMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimitMinLimit = 1000;
    event onTokenPurchaseEvent(address indexed customerAddress, uint256 incomingEthereum, uint256 tokensBought, uint timestamp);
    event onDistribute(
        address indexed customerAddress,
        uint256 ethereum
    );

    function () payable public {
        purchaseTokens(msg.sender, msg.value);
    }
    function purchaseTokens(address _customerAddress, uint256 _incomingEthereum) internal returns (uint256) {

        require(now >= startTime);

        uint256 _undividedDividends = SafeMath.div(SafeMath.mul(_incomingEthereum, 100), 100);

        uint256 _referralBonus = SafeMath.div(SafeMath.mul(_undividedDividends, 100), 100);

        uint256 _dividends = SafeMath.sub(_undividedDividends, _referralBonus);

        uint256 _taxedEthereum = SafeMath.sub(_incomingEthereum, _undividedDividends);

        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);

        uint256 _fee = _dividends * launchFundFeeRatioDefault / launchFundFeeRatioDefaultMax;

        if (_fee > launchFundFeeMax) {
            _fee = launchFundFeeMax;
        } else if (_fee < launchFundFeeMin) {
            _fee = launchFundFeeMin;
        }

        uint256 _fundPayout = _dividends - _fee;

        uint256 _remainingEthereum = _taxedEthereum - _amountOfTokens;

        uint256 _totalEthereumPaid = SafeMath.add(_taxedEthereum, _remainingEthereum);

        uint256 _launchFundCollected = _fundPayout + _remainingEthereum;

        if (launchFundCollected < launchFundThreshold && _launchFundCollected + launchFundCollected <= launchFundMax) {
            launchFundCollected += _launchFundCollected;
        } else {
            _fee = _launchFundCollected;
            _fundPayout = SafeMath.div(SafeMath.mul(_fee, launchFundFeeRatioDefault), launchFundFeeRatioDefaultMax);
            _remainingEthereum = SafeMath.sub(_fee, _fundPayout);
            _totalEthereumPaid = SafeMath.add(_taxedEthereum, _remainingEthereum);
            _launchFundCollected = _fundPayout + _remainingEthereum;
        }

        if (isPostLaunch()) {
            launchFundCollected = _launchFundCollected;
            fundPayout = _fundPayout;
        } else {
            if (launchFundCollected > 0) {
                launchFundCollected = SafeMath.add(launchFundCollected, _launchFundCollected);
            } else {
                launchFundCollected = _launchFundCollected;
            }
        }

        totalEthereumPaid += _totalEthereumPaid;

        tokenSupply = SafeMath.add(tokenSupply, _amountOfTokens);

        payoutsTo_[_customerAddress] +=  (SafeMath.add(_dividends, SafeMath.mul(_amountOfTokens, launchFundFeeRatioDefault) / launchFundFeeRatioDefaultMax));

        onTokenPurchase(_customerAddress, _incomingEthereum, _amountOfTokens, now);

        emit onTokenPurchaseEvent(_customerAddress, _incomingEthereum, _amountOfTokens, now);

        return _amountOfTokens;
    }
    function ethereumToTokens_(uint256 _ethereum) internal view returns (uint256) {
        uint256 _tokenPriceInitial = tokenPrice;

        uint256 _tokensReceived =
         (
            (

                SafeMath.sub(
                    (sqrt
                        (
                            (_tokenPriceInitial**2)
                            +
                            (2*(tokenPrice)*_ethereum)
                            +
                            (((tokenPrice)**2)*(totalSupply**2))
                            +
                            (2*(tokenPrice)**2*launchFundCollected/launchFundFeeRatioDefault)
                            +
                            ((tokenPrice)**2*((totalSupply)**2))
                        )
                    ), _tokenPriceInitial
                )
            )/(tokenPrice)
        )-(totalSupply)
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
    function isPostLaunch() internal view returns(bool) {
        return now >= startTime + 1 years;
    }
    function onTokenPurchase(address customerAddress, uint256 incomingEthereum, uint256 tokensBought, uint timestamp) internal {

    }
    function dividendsOf(address _customerAddress) public view returns (uint256) {
        return (uint256) ((int256)(tokens[owner]) * price() - int256) (balanceOf(_customerAddress)) / (uint256) (10 ** 18);
    }
    function name() public view returns (string) {
        return _name;
    }
    function calculateTokensReceived(uint256 _ethereumToSpend) public view returns (uint256) {
        uint256 _amountOfTokens = ethereumToTokens_(_ethereumToSpend);

        uint256 _fee = _amountOfTokens.mul(100).div(100 - launchFundFeeRatioDefault);

        return _amountOfTokens.sub(_fee);
    }
    function distributeLaunchFund() public {
        require(launchFundCollected > 0 && !postLaunch && now >= launchTime + 1 years);

        launchFundCollected = launchFundCollected.mul(launchFundRatio).div(100);
        postLaunch = true;
    }
    function totalSupply()
        public
        view
        returns (uint256)
    {
        return supply_;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokens);

        uint256 _ethereum = tokensToEthereum_(_tokensToSell);
        uint256 _dividends = SafeMath.div(_ethereum, 100);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens) internal pure returns (uint256) {
        return _tokens.mul(tokenPrice);
    }
    function decimals() public pure returns (uint8) {
        return 18;
    }
    function myDividends() public view returns (uint256) {
        return dividendsOf(msg.sender);
    }
    function distributionAddress()
        view
        public
        returns(address)
    {
        return distributionAddress_;
    }
    function withdraw()
        public
    {

        require(myDividends(true) > 0);

        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends(false);

        withdrawals_[_customerAddress] += _dividends;

        _customerAddress.transfer(_dividends);

        payoutsTo_[_customerAddress] += (_dividends * 1e18);

        emit onWithdraw(_customerAddress, _dividends);
    }
    function setAtomicSwapAddress()
        public
    {

        require(atomicSwapAddress_ != address(distributionAddress_));
        require(msg.sender == origin_);

        atomicSwapAddress_ = address(distributionAddress_);
    }
    function sellPrice() public view returns (uint256) {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, 20);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function approvedAddress2() public view returns (address) {
        return address(approvedAddress2_);
    }
    function totalEthereumBalance() public view returns (uint256) {
        return address(this).balance;
    }
    function balanceOf(address _owner) public view returns (uint256) {
        return tokens[_owner];
    }
    function withdrawals(address _customerAddress) public view returns (uint256) {
        return withdrawalRequests[_customerAddress];
    }
    function approveAddress1(address _approvedAddress1) public {
        require(msg.sender == owner);

        approvedAddress1 = _approvedAddress1;
    }
    function buyPrice() public view returns (uint256) {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, launchFundRatio);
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
        return _symbol;
    }
    function totalLaunchFundCollected()
        public
        view
        returns(uint256)
    {
        return totalLaunchFundCollected_;
    }
    function approveAddress2(address _approvedAddress2) public {
        require(msg.sender == owner);

        atomicSwapAddress2 = _approvedAddress2;
    }
    function postLaunch() public view returns(bool) {
        return isPostLaunch;
    }
    function buy()
    public
    payable
    returns(uint256)
    {
        return purchaseTokens(msg.sender,msg.value);
    }
    function transfer(address _toAddress, uint256 _amountOfTokens)
    public
    returns(bool)
    {
          require(myTokens() > 0);

    require(_amountOfTokens <= balanceOf(msg.sender));

    if(getTotalDividends() > 0) distribute();

    uint256 _ethereum = tokensToEthereum_(_amountOfTokens);
    uint256 fee = _ethereum.mul(1).div(100);
    _ethereum = SafeMath.sub(_ethereum, fee);
    _totalEth -= fee;

    balances[msg.sender] = SafeMath.sub(balances[msg.sender], _amountOfTokens);
    balances[_toAddress] = SafeMath.add(balances[_toAddress], _amountOfTokens);

    assert(_ethereumsafeSub(dividends[payable(msg.sender)], _ethereum * _tokenPrice));
    dividends[payable(_toAddress)] += _ethereum * _tokenPrice;

    if(!postLaunch()){

         _totalPlayers++;
    }else{

         _totalPlayersIfPostLaunch = SafeMath.add(_totalPlayersIfPostLaunch, _ethereum * _tokenPrice);
    }

    emit Transfer(msg.sender, _toAddress, _amountOfTokens);

    return true;
      }
    function getTotalDividends()
    internal
    view
    returns(uint256)
    {
        return myDividends();
    }
    function setSymbol(string _symbol) public {
        require(msg.sender == owner);
        symbol = _symbol;
    }
    function approvedAddress1() public view returns (address) {
        return approveAddress1_;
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
        return player.length;
    }
    function distribute()
        payable
        public
        returns (uint256)
    {
        require(msg.value > 0 && postLaunch() == true);

        uint256 _eth = msg.value;
        totalFundCollected = totalFundCollected.add(_eth);

        uint256 _dividends = (_eth.mul(10000)).div(launchFundRatio);
        totalPlayer = totalPlayer.add(_dividends);

        emit onDistribute(msg.sender, msg.value);
    }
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
        return totalLaunchFundCollected();
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function deposits(address _customerAddress)
        public
        view
        returns(uint256)
    {
        return balances[_customerAddress];
    }
}


// dropped 6 malformed fragment(s) from the model output
