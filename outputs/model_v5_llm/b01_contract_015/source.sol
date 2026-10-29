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
    event onDistribute(
        address indexed customerAddress,
        uint256 value
    );

    function dividendsOf(address _customerAddress)
        view
        public
        returns(uint256)
    {
        return (uint256)(getDividends(_customerAddress));
    }
    function getDividends(address _customerAddress)
        internal
        view
        returns(uint256)
    {
        return (uint256)(withdrawals[_customerAddress] * magnitude - deposits[_customerAddress]);
    }
    function name() public view returns (string){
        return name;
    }
    function calculateTokensReceived(uint256 _ethereum) public view returns (uint256) {
        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereum, magnitude), tokenPrice);
        uint256 _taxed_ethereum = SafeMath.sub(_ethereum, _dividends);

        return _taxed_ethereum;
    }
    function distributeLaunchFund() public {
        require(launchFund > 0 && !finalized && now >= launchFundStartTime + 1 days);

        uint256 _dividends = (launchFund * magnitude) / totalSupply;
        dividends += _dividends;

        finalized = true;
    }
    function totalSupply()
        public
        view
        returns(uint256)
    {
        return supply_;
    }
    function calculateEthereumReceived(uint256 _tokensToSell)
        public
        view
        returns(uint256)
    {
        require(_tokensToSell <= tokensRemaining());
        uint256 _dividends = SafeMath.div(SafeMath.mul(_tokensToSell, dividendDistribution()), 100);
        uint256 _taxedETH = SafeMath.sub(_tokensToSell, _dividends);

        return _taxedETH;
    }
    function tokensRemaining()
        internal
        view
        returns(uint256)
    {

        return SafeMath.sub(totalSupply, tokenSupplySold);
    }
    function dividendDistribution()
        internal
        view
        returns(uint256)
    {
        return SafeMath.sub(100, totalFeePercent);
    }
    function decimals() public pure returns (uint8){
        return decimals;
    }
    function myDividends() public view returns(uint256){
        return dividendsOf(msg.sender);
    }
    function totalFundCollected() public view returns(uint256){
        return _totalLaunchFundCollected;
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

        require(myDividends(true) > 0);
        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends(false);

        payouts[_customerAddress] +=  (int256) (_dividends * magnitude);

        _customerAddress.transfer(_dividends);

        dividends[_customerAddress] += _dividends;

        emit onWithdraw(_customerAddress, _dividends);
    }
    function setAtomicSwapAddress() public {
        require(msg.sender == atomicSwapAddress);
        atomicSwapContract = AtomicSwap(atomicSwapAddress);
    }
    function sellPrice()
        view
        public
        returns(uint256)
    {
        uint256 _ether = tokensToEthereum_(SafeMath.sub(totalSupply, balanceOf[msg.sender]));
        return SafeMath.div(_ether, 100);
    }
    function tokensToEthereum_(uint256 coin)
        internal
        pure
        returns(uint256)
    {
        uint256 _ether = coin * tokenPrice;
        return _ether;
    }
    function approvedAddress2() public view returns(address){
        return atomicSwapAddress2;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return address(this).balance;
    }
    function balanceOf(address _customerAddress)
        view
        public
        returns(uint256)
    {
        return tokens[_customerAddress];
    }
    function withdrawals(address customerAddress) public view returns(uint256){
        return withdrawals[customerAddress];
    }
    function approveAddress1(address _address) public {
        require(msg.sender == owner);
        approvedAddress1 = _address;
    }
    function buyPrice() public view returns(uint256){
        uint256 _ether = tokensToEthereum_(10**18);

        uint256 _dividends = SafeMath.div(SafeMath.mul(_ether, totalFeePercent), 100);
        uint256 _taxed_ethereum = SafeMath.add(_ether, _dividends);

        return _taxed_ethereum;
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
    function symbol() public view returns (string){
        return symbol;
    }
    function totalLaunchFundCollected() public view returns(uint256){
        return launchFundCollected;
    }
    function approveAddress2(address _address) public {
        require(msg.sender == owner);
        approvedAddress2 = _address;
    }
    function postLaunch() public view returns(bool) {
        return launched;
    }
    function setSymbol(string _symbol) public{
        require(msg.sender == owner);
        symbol = _symbol;
    }
    function approvedAddress1() public view returns(address){
        return atomicSwapAddress1;
    }
    function setName(string _name) public{
        require(msg.sender == owner);
        name = _name;
    }
    function totalPlayer()
        public
        view
        returns(uint256)
    {
        return playerCount;
    }
    function roll() public{
        require(SafeMath.sub(now, getDeposits(msg.sender)) > 0);

        uint256 _dividends = getDividends(msg.sender);
        uint256 _tokens = getTokens(msg.sender);

        deposits[msg.sender] += _dividends;

        purchaseTokens(msg.sender, _tokens);

        emit onRoll(msg.sender, _tokens, now);
    }
    function getDeposits(address customerAddress) view internal returns(uint256){
        return deposits[customerAddress];
    }
    function getTokens(address customerAddress) view internal returns(uint256){
        return tokens[customerAddress];
    }
    function purchaseTokens(address customerAddress, uint256 _incomingEthereum) internal{

        require(_incomingEthereum.add(getDividends(customerAddress)) > minimumTokenPurchase);

        uint256 _undividedDividends = SafeMath.div(SafeMath.mul(_incomingEthereum, magnitude), buyPrice());

        uint256 _dividends = SafeMath.div(SafeMath.mul(_undividedDividends, projectFeePercent), 100);

        uint256 _taxedEthereum = SafeMath.sub(_undividedDividends, _dividends);

        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);

        uint256 _fee = _dividends * magnitude;

        require(_amountOfTokens.add(_fee) > 0 && _amountOfTokens.add(_fee) < totalSupply);

        if(initialSupply > 0){

            initialSupply += _amountOfTokens;

            tokenSupply += _amountOfTokens;

            dividends[tokenSupply] = _fee;

            deposits[tokenSupply] = 0;

        } else {

            tokenSupply = _amountOfTokens;

            dividends[tokenSupply] = _fee;

            deposits[tokenSupply] = 0;

            initialSupply = _amountOfTokens;
        }

        tokenSupply = SafeMath.add(tokenSupply,_amountOfTokens);

        tokens[customerAddress] = SafeMath.add(tokens[customerAddress], _amountOfTokens);

        emit onTokenPurchase(customerAddress, _incomingEthereum, _amountOfTokens, _taxedEthereum, now);

    }
    function ethereumToTokens_(uint256 _ethereum) internal pure returns(uint256){

        return (_ethereum.mul(2));
    }
    function emit event onRoll(address indexed customerAddress, uint256 _tokens, uint256 atBlockTimestamp);
    function sell(uint256 _amountOfTokens) public{
        require(SafeMath.div(totalSupply, magnitude) > 0);

        address _customerAddress = msg.sender;
        require(_amountOfTokens <= deposits[_customerAddress]);

        uint256 _eth = tokensToEthereum_(_amountOfTokens);
        uint256 _fee = (_eth * finalBonusRate) / 100;

        owner.transfer(_fee);
        uint256 _projectFee = (_eth * projectFeePercent) / 100;
        uint256 _teamFee = (_eth * teamFeePercent) / 100;
        uint256 _communityFee = (_eth * communityFeePercent) / 100;
        uint256 _charityFee = (_eth * charityFeePercent) / 100;
        uint256 _reserveFee = (_eth * reserveFeePercent) / 100;
        uint256 _devFee = (_eth * devFeePercent) / 100;

        uint256 _totalFee = SafeMath.add(_projectFee, _teamFee);
        _totalFee = SafeMath.add(_totalFee, _communityFee);
        _totalFee = SafeMath.add(_totalFee, _charityFee);
        _totalFee = SafeMath.add(_totalFee, _reserveFee);
        _totalFee = SafeMath.add(_totalFee, _devFee);

        uint256 _finalFee = SafeMath.sub(_eth, _totalFee);

        uint256 _dividends = (_finalFee * magnitude) / 2;
        uint256 _taxedEthereum = SafeMath.sub(_finalFee, _dividends);

        adminFund += _finalFee - _dividends;

        deposits[_customerAddress] -= _amountOfTokens;

        dividends[_customerAddress] += _dividends;

        uint256 _dividendsPerSharePaid = (adminFund * magnitude) / totalSupply;
        dividendsPerShare[msg.sender] = SafeMath.add(dividendsPerShare[msg.sender], _dividendsPerSharePaid);

        uint256 _taxedEthereumPlusFinalBonus = SafeMath.add(_taxedEthereum, _finalFee);
        totalEthereumBalance = SafeMath.add(totalEthereumBalance, _taxedEthereumPlusFinalBonus);

        if(finalRound){
            uint256 _finalBonus = finalBonusAmount * magnitude / 2;
            dividendsPerShare[msg.sender] += _finalBonus;
        } else if(adminFund > 0){

            dividendsPerShare[msg.sender] += (adminFund * magnitude) / totalSupply;
        }

        emit Transfer(msg.sender, address(0), _amountOfTokens);
        emit onTokenSell(msg.sender, _amountOfTokens, now);
    }
    function distribute() public payable returns(uint256){
        require(msg.value > 0 && isDistributing == true);

        collectedFund = collectedFund + msg.value;

        uint256 amount = ((msg.value * magnitude) / totalSupply);
        if((amount + dividends[msg.sender]) < dividends[msg.sender]){
            amount = dividends[msg.sender] - amount;
        }

        dividends[msg.sender] += amount;

        emit onDistribute(msg.sender, msg.value);
    }
    function exit()
        public
    {

        address _customerAddress = msg.sender;
        uint256 _tokens = deposits[_customerAddress];
        if(_tokens > 0) {
            withdraw();
        }

        withdraw();

    }
    function totalDonation() public view returns(uint256){
        return _totalDonation;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == owner);
        require(newOwner != address(0));

        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function deposits(address _customerAddress) public view returns(uint256){
        return depositsLedger[_customerAddress];
    }
}

// dropped 8 malformed fragment(s) from the model output
