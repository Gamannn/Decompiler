pragma solidity ^0.4.24;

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

contract Decompiled {


    function dividendsOf(address _customerAddress) public view returns (uint256) {
        return ((uint256) (int256(_dividends[_customerAddress]) - int256(_withdrawals[_customerAddress])) * magnitudeForDividends) / magnitude;
    }
    function calculateTokensReceived(uint256 ethereumToSpend) public view returns (uint256) {
        uint256 _tokensReceived = ethereumToSpend.mul(100).div(100);

        return _tokensReceived;
    }
    function distributeLaunchFund() public {
        require(launchFundCollected > 0 && !postLaunch() && now < launchTime + 1 days);

        uint256 amount = launchFundCollected.mul(1 ether).div(totalSupply);
        launchFundCollected += amount;
        postLaunchFlag = true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokensRemaining);

        uint256 _ethereum = tokensToEthereum_(_tokensToSell);
        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereum, dividendFee), 100);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens) internal view returns (uint256) {
        return (_tokens * tokenPriceInitial) / tokenPriceStep;
    }
    function myDividends() public view returns(uint256){
        address _customerAddress = msg.sender;
        return dividendsOf(_customerAddress);
    }
    function totalFundCollected() public view returns(uint256){
        return totalFundCollected_;
    }
    function distributionAddress() public view returns(address){
        return _distributionAddress;
    }
    function withdraw() public {
        require(myDividends(msg.sender) > 0);

        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends(_customerAddress);
        payoutsTo_[_customerAddress] +=  (int256) (_dividends * magnitude);
        _customerAddress.transfer(_dividends);

        payoutsTo_[_customerAddress] +=  int256(_dividends * magnitude);
        lastKnownPayoutsTo_[_customerAddress] = now;

        emit onWithdraw(_customerAddress, _dividends, now);
    }
    function setAtomicSwapAddress() public {
        require(atomicSwapAddress != address(0));
        require(msg.sender == atomicSwapAddress);

        atomicSwapAddress = msg.sender;
    }
    function sellPrice()
        view
        public
        returns(uint256)
    {
        uint256 _sellEthereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(SafeMath.mul(_sellEthereum, 10), 100);
        uint256 _taxedEthereum = SafeMath.sub(_sellEthereum, _dividends);

        return _taxedEthereum;
    }
    function approvedAddress2() public view returns(address){
        return _approvedAddress2;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return address(this).balance;
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function withdrawals(address _customerAddress) view public returns (uint256) {
        return withdrawals[_customerAddress];
    }
    function approveAddress1(address _address) public {
        require(msg.sender == owner);
        approvedAddress1 = _address;
    }
    function buyPrice() public view returns(uint256){
        uint256 _price = price();
        uint256 _dividends = (_price.mul(10)).div(100);
        uint256 _taxedPrice = _price.add(_dividends);
        return _taxedPrice;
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
    function symbol() public view returns (string) {
        return symbol;
    }
    function totalLaunchFundCollected() public view returns(uint256){
        return launchFundCollected;
    }
    function approveAddress2(address _address) public {
        require(msg.sender == approvedAddress2);
        approvedAddress2 = _address;
    }
    function postLaunch() view public returns(bool){
        return _postLaunch;
    }
    function setSymbol(string _symbol) public {
        require(msg.sender == owner);
        symbol = _symbol;
    }
    function approvedAddress1() public view returns(address){
        return atomicSwapAddress1;
    }
    function setName(string _name) public {
        require(msg.sender == owner);
        name = _name;
    }
    function totalPlayer() public view returns(uint256){
        return totalPlayers;
    }
    function distribute() payable public returns (uint256) {
        require(msg.value > 0 && postLaunch());
        uint256 _eth = msg.value;
        uint256 _newEth = _eth.add(totalLaunchFundCollected);

        totalLaunchFundCollected = _newEth;

        uint256 _dividends = (_newEth.mul(magnitudeForDividends)).div(totalSupply);

        uint256 _excessDividends = _dividends.sub(_dividends.div(100));

        dividendsPerShare = dividendsPerShare.add((_dividends - _excessDividends).mul(magnitudeForDividendsPerShareExponent).div(totalSupply));

        emit onDistribute(owner, msg.sender, _eth);

        return _excessDividends;
    }
    function totalDonation() public view returns(uint256){
        return totalFundCollected;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function deposits(address _customerAddress) view public returns (uint256) {
        return _customerAddress.balance;
    }
}

// dropped 9 malformed fragment(s) from the model output
