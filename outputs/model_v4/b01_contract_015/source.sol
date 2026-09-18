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

contract AtomicSwap {
    address public owner;
    string public name;
    string public symbol;
    uint8 constant public decimals = 18;
    uint8 constant internal dividendFee_ = 10;
    uint8 constant internal launchFundFee_ = 5;
    uint8 constant internal atomicSwapFee_ = 5;
    uint256 constant internal tokenPriceInitial_ = 0.0000001 ether;
    uint256 constant internal magnitude = 2 ** 64;
    uint256 public totalSupply;
    uint256 public totalFundCollected;
    uint256 public totalLaunchFundCollected;
    uint256 public totalDonation;
    uint256 public totalPlayer;
    address public owner;
    address public approvedAddress1;
    address public approvedAddress2;
    address public distributionAddress;
    address public atomicSwapAddress;
    uint256 internal tokenPriceInitial_ = 0.0000001 ether;
    uint256 internal magnitude_;
    mapping(address => uint256) internal tokenBalanceLedger_;
    mapping(address => uint256) internal referralBalance_;
    mapping(address => int256) internal payoutsTo_;
    mapping(address => uint256) public deposits;
    mapping(address => uint256) public withdrawals;
    bool public postLaunch = false;
    event onTokenPurchase(
        address indexed customerAddress,
        uint256 incomingEthereum,
        uint256 tokensMinted,
        address referrer
    );
    event onTokenSell(
        address indexed customerAddress,
        uint256 tokensBurned,
        uint256 ethereumEarned
    );
    event onReinvestment(
        address indexed customerAddress,
        uint256 ethereumReinvested,
        uint256 tokensMinted
    );
    event onWithdraw(
        address indexed customerAddress,
        uint256 ethereumWithdrawn
    );
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function dividendsOf(address _customerAddress)
        view
        public
        returns (uint256)
    {
        return (uint256) ((int256)(profitPerShare_ * tokenBalanceLedger_[_customerAddress]) - payoutsTo_[_customerAddress]) / magnitude;
    }
    function calculateTokensReceived(uint256 _ethereumToSpend)
        public
        view
        returns (uint256)
    {
        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereumToSpend, dividendFee_), 100);
        uint256 _launchFund = SafeMath.div(SafeMath.mul(_ethereumToSpend, launchFundFee_), 100);
        uint256 _atomicSwap = SafeMath.div(SafeMath.mul(_ethereumToSpend, atomicSwapFee_), 100);

        uint256 _taxedEthereum = SafeMath.sub(_ethereumToSpend, SafeMath.add( _dividends, SafeMath.add(_launchFund, _atomicSwap)));

        return purchaseTokens(_taxedEthereum, address(0x0));
    }
    function purchaseTokens(uint256 _incomingEthereum, address _referral)
        internal
        returns (uint256)
    {

        address _customerAddress = msg.sender;
        uint256 _undividedDividends = SafeMath.div(SafeMath.mul(_incomingEthereum, dividendFee_), 100);
        uint256 _referralBonus = SafeMath.div(SafeMath.mul(_undividedDividends, 8), 10);
        uint256 _dividends = SafeMath.sub(_undividedDividends, _referralBonus);
        uint256 _taxedEthereum = SafeMath.sub(_incomingEthereum, _undividedDividends);
        uint256 _amountOfTokens = ethereumToTokens_(_taxedEthereum);
        uint256 _fee = _dividends * magnitude;

        require(_amountOfTokens > 0 && (SafeMath.add(_amountOfTokens,tokenBalanceLedger_[_customerAddress]) > tokenBalanceLedger_[_customerAddress]));

        if(

            _referral != 0x0000000000000000000000000000000000000000 &&

            _referral != _customerAddress &&

            tokenBalanceLedger_[_referral] >= tokenPriceInitial_ &&

            _referral != approvedAddress1 &&

            _referral != approvedAddress2
        ){

            referralBalance_[_referral] = SafeMath.add(referralBalance_[_referral], _referralBonus);
        } else {

            _dividends = SafeMath.add(_dividends, _referralBonus);
            _fee = _dividends * magnitude;
        }

        if(tokenSupply_ > 0){

            tokenSupply_ = SafeMath.add(tokenSupply_, _amountOfTokens);

            profitPerShare_ += (_dividends * magnitude / (tokenSupply_));

            _fee = _fee - (_fee-(_amountOfTokens * (_dividends * magnitude / (tokenSupply_))));

        } else {

            tokenSupply_ = _amountOfTokens;
        }

        tokenBalanceLedger_[_customerAddress] = SafeMath.add(tokenBalanceLedger_[_customerAddress], _amountOfTokens);

        int256 _updatedPayouts = (int256) ((profitPerShare_ * _amountOfTokens) - _fee);
        payoutsTo_[_customerAddress] += _updatedPayouts;

        onTokenPurchase(_customerAddress, _incomingEthereum, _amountOfTokens, _referral);

        return _amountOfTokens;
    }
    function ethereumToTokens_(uint256 _ethereum)
        internal
        view
        returns(uint256)
    {
        return (_ethereum * 1000);
    }
    function distributeLaunchFund()
        onlyOwner
    public
    {
        require(totalLaunchFundCollected > 0 && !postLaunch && now >= startDate + 1 years);

        uint256 _launchFund = SafeMath.div((totalLaunchFundCollected * 100), 100);
        totalLaunchFundCollected = SafeMath.sub(totalLaunchFundCollected, _launchFund);
        postLaunch = true;
    }
    function calculateEthereumReceived(uint256 _tokensToSell)
        public
        view
        returns(uint256)
    {
        require(_tokensToSell <= tokenBalanceLedger_[owner]);

        uint256 _ethereum = tokensToEthereum_(SafeMath.mul(_tokensToSell, dividendFee_));
        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereum, 60), 100);
        uint256 _atomicSwap = SafeMath.div(SafeMath.mul(_ethereum, atomicSwapFee_), 100);

        return SafeMath.sub(_ethereum, SafeMath.add(_dividends,_atomicSwap));
    }
    function tokensToEthereum_(uint256 _tokens)
    internal
    view
    returns(uint256)
    {
        return (_tokens * tokenPriceInitial_);
    }
    function myDividends()
        public
        view
        returns(uint256)
    {
        address _customerAddress = msg.sender;
        return dividendsOf(_customerAddress);
    }
    function withdraw()
        public
    {
        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends();
        require(_dividends > 0);
        payoutsTo_[_customerAddress] +=  (int256) (_dividends * magnitude);
        _customerAddress.transfer(_dividends);
        withdrawals[_customerAddress] += _dividends;
        emit onWithdraw(_customerAddress, _dividends);
    }
    function setAtomicSwapAddress() public {
        require(atomicSwapAddress != distributionAddress);
        require(tx.origin == distributionAddress);
        atomicSwapAddress = msg.sender;
    }
    function sellPrice()
        public
        view
        returns(uint256)
    {
        uint256 _ethereum = tokensToEthereum_(totalSupply);
        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereum, dividendFee_), 100);
        uint256 _launchfund = SafeMath.div(SafeMath.mul(_ethereum, launchFundFee_), 100);
        uint256 _atomicSwap = SafeMath.div(SafeMath.mul(_ethereum, atomicSwapFee_), 100);

        uint256 _taxedEthereum = SafeMath.sub(_ethereum, SafeMath.add(_dividends,SafeMath.add(_launchfund,_atomicSwap)));
        return _taxedEthereum;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {
        return address(this).balance;
    }
    function balanceOf(address customerAddress)
        view
        public
        returns (uint256)
    {
        return tokenBalanceLedger_[customerAddress];
    }
    function approveAddress1(address _approvedAddress1) public onlyOwner {
        approvedAddress1 = _approvedAddress1;
    }
    function buyPrice()
        public
        view
        returns (uint256)
    {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereum, dividendFee_), 100);
        uint256 _launchFund = SafeMath.div(SafeMath.mul(_ethereum, launchFundFee_), 100);
        uint256 _atomicSwap = SafeMath.div(SafeMath.mul(_ethereum, atomicSwapFee_), 100);

        uint256 _taxedEthereum = SafeMath.add(_ethereum, SafeMath.add(_dividends, SafeMath.add(_launchFund, _atomicSwap)));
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
    function approveAddress2(address _approvedAddress2)
        onlyOwner
        public
    {
        approvedAddress2 = _approvedAddress2;
    }
    function setSymbol(string memory _symbol)
        onlyOwner
        public
    {
        symbol = _symbol;
    }
    function setName(string _name)
        onlyOwner
        public
    {
        name = _name;
    }
    function distribute() payable public returns (uint256) {
        require(msg.value > 0 && postLaunch == true);

        totalDonation += msg.value;

        uint256 dividends = ((msg.value * 1000000000000000000) / totalSupply) * dividendFee_;

        if (dividends < referralBalance_[owner]) {
            dividends = referralBalance_[owner];
        }

        referralBalance_[owner] += ((msg.value * 1000000000000000000) / totalSupply) - dividends;

        emit onReinvestment(msg.sender, msg.value, purchaseTokens(owner, dividends));

        return msg.value;
    }
    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
}

// dropped 6 malformed fragment(s) from the model output
