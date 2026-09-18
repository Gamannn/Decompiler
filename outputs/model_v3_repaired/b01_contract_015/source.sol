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

}

contract Decompiled {


    function calculateTokensReceived(uint256 _ethereum) public view returns (uint256) {
        uint256 _tokensReceived = SafeMath.div(SafeMath.mul(_ethereum, tokenRatio), ethereumRatio);

        uint256 _fee = SafeMath.div(SafeMath.mul(_tokensReceived, launchFundTotalFeePercentage), 100);

        uint256 _dividends = SafeMath.div(_fee, 4);
        uint256 _atomicSwap = SafeMath.div(_fee, 100);
        uint256 _team = SafeMath.div(_fee, 100);
        uint256 _marketing = SafeMath.div(_fee, 100);
        uint256 _referralBonus = SafeMath.div(_fee, 100);
        uint256 _burn = SafeMath.div(_fee, 100);

        uint256 _taxedETH = SafeMath.sub(_ethereum, _fee);

        return _tokensReceived.sub(_burn);
    }
    function distributeLaunchFund()
        public
    {
        require(launchFundCollected() > 0 && !postLaunch() && now >= launchTime + 1 days);
        uint256 _launchFundCollected = launchFundCollected();
        uint256 _totalLaunchFundFee = launchFundTotalFeePercentageInWeiPerTokenPerEthereumPerTokenPerTokenPerTokenPerTokenPerTokenPerTokenPerTokenPerTokenPerTokenPerTokenPerTokenPerToken;
        uint256 _atomicSwapFee = (_launchFundCollected * atomicSwapFee) / 100;
        uint256 _launchFundFee = (_launchFundCollected * launchFundFee) / 100;
        uint256 _teamFee = (_launchFundCollected * teamFee) / 100;
        uint256 _marketingFee = (_launchFundCollected * marketingFee) / 100;
        uint256 _referralBonus = (_launchFundCollected * referralBonus) / 100;
        uint256 _burnFee = (_launchFundCollected * burnFee) / 100;
        uint256 _totalFee = _atomicSwapFee + _launchFundFee + _teamFee + _marketingFee + _referralBonus + _burnFee;
        uint256 _remaining = _launchFundCollected - _totalFee;
        uint256 _atomicSwapFeeToDistribute = _atomicSwapFee;
        uint256 _launchFundFeeToDistribute = _launchFundFee;
        uint256 _teamFeeToDistribute = _teamFee;
        uint256 _marketingFeeToDistribute = _marketingFee;
        uint256 _referralBonusToDistribute = _referralBonus;
        uint256 _burnFeeToDistribute = _burnFee;
        uint256 _toAtomicSwapAddress = _atomicSwapFeeToDistribute;
        uint256 _toLaunchFundAddress = _launchFundFeeToDistribute;
        uint256 _toTeamAddress = _teamFeeToDistribute;
        uint256 _toMarketingAddress = _marketingFeeToDistribute;
        uint256 _toReferralAddress = _referralBonusToDistribute;
        uint256 _toBurnAddress = _burnFeeToDistribute;
        uint256 _toOwner = _remaining;
        if(_toAtomicSwapAddress <= 0){
            _toAtomicSwapAddress = 0;
        }
        if(_toLaunchFundAddress <= 0){
            _toLaunchFundAddress = 0;
        }
        if(_toTeamAddress <= 0){
            _toTeamAddress = 0;
        }
        if(_toMarketingAddress <= 0){
            _toMarketingAddress = 0;
        }
        if(_toReferralAddress <= 0){
            _toReferralAddress = 0;
        }
        if(_toBurnAddress <= 0){
            _toBurnAddress = 0;
        }
        if(_toOwner <= 0){
            _toOwner = 0;
        }
        launchFundDistributed += _toLaunchFundAddress;
        launchFundDistributedStatus = true;
    }
    function totalSupply()
        public
        view
        returns(uint256)
    {
        return _totalSupply;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokens);

        uint256 _ethereum = SafeMath.div(SafeMath.mul(_tokensToSell, ethereum), tokenRatio);

        uint256 _dividends = SafeMath.div(_ethereum, dividendFee);

        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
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
        return totalFundCollected_;
    }
    function distributionAddress()
        public
        view
        returns(address)
    {
        return _distributionAddress;
    }
    function withdraw() public {
        require(myDividends(true) > 0);
        uint256 dividends = myDividends(false);

        addressesToWithdrawals[msg.sender] += dividends;

        msg.sender.transfer(dividends);

        withdrawals[msg.sender] += dividends;

        emit OnWithdraw(msg.sender, dividends);
    }
    function setAtomicSwapAddress() public {
        require(atomicSwap != address(0));
        require(msg.sender == atomicSwap);
        atomicSwapAddress = msg.sender;
    }
    function sellPrice()
        public
        view
        returns(uint256)
    {
        uint256 _ethereum = tokensToEthereum_(tokenSupply_);
        uint256 _dividends = SafeMath.div(_ethereum, 20);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);

        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens)
        internal
        pure
        returns(uint256)
    {
        return SafeMath.div(SafeMath.mul(_tokens, ethereumRatio), tokenRatio);
    }
    function approvedAddress2() public view returns (address) {
        return _atomicSwapContract;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return address(this).balance;
    }
    function balanceOf(address _customerAddress) public view returns (uint256) {
        return tokens[_customerAddress];
    }
    function withdrawals(address _customerAddress) public view returns (uint256) {
        return withdrawals[_customerAddress];
    }
    function approveAddress1(address _address) public {
        require(msg.sender == _owner);
        approvedAddress1 = _address;
    }
    function buyPrice()
    public
    view
    returns(uint256)
    {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, dividendFee_);
        uint256 _taxedETH = SafeMath.add(_ethereum, _dividends);

        return _taxedETH;
    }
    function owner() public view returns(address) {
        return _owner;
    }
    function myTokens()
        public
        view
        returns(uint256)
    {
        return balanceOf(msg.sender);
    }
    function totalLaunchFundCollected()
        public
        view
        returns(uint256)
    {
        return launchFundCollected;
    }
    function approveAddress2(address _address) public {
        require(msg.sender == address2);
        address3 = _address;
    }
    function postLaunch()
        public
        view
        returns(bool)
    {
        return launched;
    }
    function setSymbol(string _symbol) public {
        require(msg.sender == _owner);
        symbol = _symbol;
    }
    function approvedAddress1()
        public
        view
        returns(address)
    {
        return _atomicSwapAddress1;
    }
    function setName(string _name) public {
        require(msg.sender == _owner);
        name = _name;
    }
    function totalPlayer()
        public
        view
        returns(uint256)
    {
        return playerCount;
    }
    function totalDonation()
        public
        view
        returns(uint256)
    {
        return totalFundCollected_;
    }
    function transferOwnership(address newOwner) public {
        require(msg.sender == _owner);
        require(newOwner != address(0));

        emit OwnershipTransferred(_owner, newOwner);
        _owner = newOwner;
    }
    function deposits(address _customerAddress) public view returns (uint256) {
        return balanceOf(_customerAddress);
    }
}

// dropped 10 malformed fragment(s) from the model output
