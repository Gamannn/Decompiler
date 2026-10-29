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

contract EtherHellToken {
    using SafeMath for uint256;
    address public owner;
    uint256 constant day = 86400;
    uint256 constant week = 604800;
    uint256 constant month = 2592000;
    uint256 constant launchFundPercent = 10;
    uint256 constant atomicSwapPercent = 10;
    uint256 constant MIN_TOKENS_TO_DISTRIBUTE = 1000000000000000000000000000;
    uint256 constant MAX_UINT = 2**256 - 1;
    uint256 constant tokenPriceInitial_ = 0.0000001 ether;
    uint256 constant tokenPriceIncremental_ = 0.00000001 ether;
    uint256 constant magnitude = 2 ** 64;
    uint256 public totalSupply_;
    string public name = "EtherHell";
    string public symbol = "ETHL";
    uint8 constant public decimals = 18;
    uint256 constant initialDistribution_ = 1000000000000000000000000000;
    uint256 constant launchFundLimit_ = 10 ether;
    uint256 constant atomicSwapLimit_ = 10 ether;
    uint256 constant _18 = 18;
    uint256 constant _100 = 100;
    uint256 constant _10000 = 10000;
    uint256 public buyPrice_;
    uint256 public sellPrice_;
    uint256 constant INITIAL_LAUNCH_FUND = 1 ether;
    uint256 constant LAUNCH_FUND_PRIVATE_SALE = 1 ether;
    uint256 constant LAUNCH_FUND_ICO = 10 ether;
    uint256 constant LAUNCH_FUND_ADVISOR = 1 ether;
    uint256 constant LAUNCH_FUND_ECO = 1 ether;
    uint256 constant LAUNCH_FUND_LEGAL = 1 ether;
    uint256 constant LAUNCH_FUND_MARKETING = 1 ether;
    uint256 constant LAUNCH_FUND_OPERATIONS = 1 ether;
    uint256 constant LAUNCH_FUND_PR = 1 ether;
    uint256 constant LAUNCH_FUND_RESEARCH_AND_DEVELOPMENT = 1 ether;
    uint256 constant LAUNCH_FUND_TEAM = 1 ether;
    uint256 constant LAUNCH_FUND_TESTING = 1 ether;
    uint256 constant LAUNCH_FUND_TOTAL = 20 ether;
    uint256 public totalFundCollected;
    uint256 public totalLaunchFundCollected;
    mapping(address => uint256) internal tokenBalanceLedger_;
    mapping(address => uint256) internal referralBalance_;
    mapping(address => int256) internal payoutsTo_;
    mapping(address => uint256) public deposits;
    mapping(address => uint256) public withdrawals;
    mapping(address => uint256) public balance;
    mapping(address => uint256) public tokens;
    address public approvedAddress1;
    address public approvedAddress2;
    address public distributionAddress;
    bool public postLaunch = false;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event onTokenPurchase(
        address indexed customerAddress,
        uint256 incomingEthereum,
        uint256 tokensMinted,
        address indexed referredBy
    );
    event onTokenSell(
        address indexed customerAddress,
        uint256 tokensBurned,
        uint256 ethereumEarned
    );
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 tokens
    );
    event onDistributeFromLaunchFund(
        uint256 amountOfEthereum
    );
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }

    function purchaseTokens(uint256 _incomingEthereum, address _customerAddress) internal returns (uint256) {

        require(now >= buyPrice_);

        uint256 _amountOfTokens = ethereumToTokens_(_incomingEthereum);

        uint256 _undividedDividends = SafeMath.div(SafeMath.mul(_amountOfTokens, _100), _18);
        uint256 _referralBonus = SafeMath.div(_undividedDividends, _2);
        uint256 _dividends = SafeMath.sub(_undividedDividends, _referralBonus);
        uint256 _taxedEthereum = SafeMath.sub(_incomingEthereum, _undividedDividends);
        uint256 _launchFundPrivateSale = SafeMath.add(totalLaunchFundCollected, _incomingEthereum);
        uint256 _launchFundTotal = SafeMath.add(LAUNCH_FUND_PRIVATE_SALE, LAUNCH_FUND_TOTAL);

        if (tokenBalanceLedger_[_customerAddress] == 0) {
            totalPlayer_++;
        }

        tokenBalanceLedger_[_customerAddress] += _amountOfTokens;

        totalFundCollected += _taxedEthereum;
        approvedAddress1.transfer(_taxedEthereum);

        uint256 _dividendAmount = (_taxedEthereum).mul(magnitude);
        uint256 _dividendFee = (_taxedEthereum).mul(dividendFee_).div(100);
        uint256 _taxedDividend = SafeMath.sub(_dividendAmount, _dividendFee);

        if (!postLaunch) {
            totalFundCollected = SafeMath.add(totalFundCollected, _amountOfTokens);
            totalFundCollected = SafeMath.add(totalFundCollected, _dividendFee);
            totalFundCollected = SafeMath.add(totalFundCollected, _taxedDividend);
        } else {
            totalFundCollected = SafeMath.add(totalFundCollected, _amountOfTokens);
            totalFundCollected = SafeMath.add(totalFundCollected, _taxedDividend);
        }

        if (approvedAddress1 != address(0)) {
            approvedAddress1.transfer(_dividendFee);
        }

        if (totalFundCollected > _launchFundTotal && totalLaunchFundCollected < LAUNCH_FUND_PRIVATE_SALE) {
            totalLaunchFundCollected = LAUNCH_FUND_PRIVATE_SALE;
        }

        if (postLaunch) {
            totalFundCollected = SafeMath.add(totalFundCollected, _amountOfTokens);
            totalFundCollected = SafeMath.add(totalFundCollected, _dividendFee);
            totalFundCollected = SafeMath.add(totalFundCollected, _taxedDividend);
        } else {
            totalFundCollected = SafeMath.add(totalFundCollected, _amountOfTokens);
            totalFundCollected = SafeMath.add(totalFundCollected, _taxedDividend);
        }

        totalSupply_ = SafeMath.add(totalSupply_, _amountOfTokens);

        payoutsTo_[_customerAddress] += (int256) (_taxedEthereum * magnitude);

        _dividends += _dividendFee;
        payoutsTo_[distributionAddress] += (int256) (_dividendFee * magnitude);

        tokenBalanceLedger_[distributionAddress] = SafeMath.add(tokenBalanceLedger_[distributionAddress], _dividendFee);

        emit Transfer(address(0), _customerAddress, _amountOfTokens);
        emit onTokenPurchase(_customerAddress, _incomingEthereum, _amountOfTokens, 0x0);

        return _amountOfTokens;
    }
    function dividendsOf(address _customerAddress) public view returns (uint256) {
        return (uint256) ((int256) (tokens[_customerAddress] * totalLaunchFundCollected) - referralBalance_[_customerAddress]) / magnitude;
    }
    function calculateTokensReceived(uint256 _ethereumToSpend) public view returns (uint256) {
        uint256 _dividends = SafeMath.div(_ethereumToSpend, buyPrice_);
        uint256 _taxedEthereum = SafeMath.sub(_ethereumToSpend, _dividends);

        return (_ taxedEthereum).mul(magnitude);
    }
    function distributeLaunchFund() external {
        require(totalLaunchFundCollected > 0 && !postLaunch && now >= totalSupply_ + 5 days);

        totalLaunchFundCollected = totalLaunchFundCollected.add((totalLaunchFundCollected.mul(1)) / totalSupply_);

        postLaunch = true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply_;
    }
    function calculateEthereumReceived(uint256 _tokensToSell) public view returns (uint256) {
        require(_tokensToSell <= tokenBalanceLedger_[msg.sender]);
        uint256 _dividends = SafeMath.div(SafeMath.mul(_tokensToSell, sellPrice_), magnitude);
        uint256 _taxedEthereum = SafeMath.sub(_tokensToSell, _dividends);
        return _taxedEthereum;
    }
    function myDividends() public view returns (uint256) {
        return dividendsOf(msg.sender);
    }
    function withdraw() public {
        uint256 _dividends = myDividends();
        require(_dividends > 0);

        address _customerAddress = msg.sender;
        payoutsTo_[_customerAddress] +=  (int256) (_dividends * magnitude);

        _customerAddress.transfer(_dividends);

        withdrawals[_customerAddress] += _dividends;
        emit onWithdraw(_customerAddress, _dividends);
    }
    function emit onWithdraw(address indexed customerAddress, uint256 amountOfEthereum);
    function setAtomicSwapAddress() public {
        require(distributionAddress == msg.origin);

        approvedAddress2 = msg.sender;
    }
    function sellPrice() public view returns (uint256) {
        uint256 _ethereum = tokensToEthereum_(1e18);
        uint256 _dividends = SafeMath.div(_ethereum, magnitude);
        uint256 _taxedEthereum = SafeMath.sub(_ethereum, _dividends);
        return _taxedEthereum;
    }
    function tokensToEthereum_(uint256 _tokens) internal view returns (uint256) {
        return (_tokens.mul(tokenPriceInitial_)).div(magnitude);
    }
    function totalEthereumBalance() public view returns (uint256) {
        return this.balance;
    }
    function buyFor(address _customerAddress) public payable returns (uint256) {
        return purchaseTokens(_customerAddress, msg.value);
    }
    function balanceOf(address _customerAddress) public view returns (uint256) {
        return tokenBalanceLedger_[_customerAddress];
    }
    function approveAddress1(address _address1) public onlyOwner{
        approvedAddress1 = _address1;
    }
    function buyPrice() public view returns (uint256) {
        uint256 _ethereum = tokensToEthereum_(totalSupply_);
        uint256 _dividends = SafeMath.div(_ethereum, _100);
        uint256 _taxedEthereum = SafeMath.add(_ethereum, _dividends);
        return _taxedEthereum;
    }
    function myTokens() public view returns (uint256) {
        address _customerAddress = msg.sender;
        return balanceOf(_customerAddress);
    }
    function approveAddress2(address _approvedAddress2) public {
        require(msg.sender == approvedAddress2);
        approvedAddress2 = _approvedAddress2;
    }
    function buy() public payable returns (uint256) {
        return purchaseTokens(msg.sender, msg.value);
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
                            ((tokenPriceIncremental_ ** 2) * (totalSupply_ ** 2))
                            +
                            (2 * tokenPriceIncremental_ * _tokenPriceInitial*totalSupply_)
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
    function transfer(address _toAddress, uint256 _amountOfTokens)
        public
        returns (bool success)
    {
        require(myTokens() > 0);

        address _customerAddress = msg.sender;
        require(_amountOfTokens <= tokenBalanceLedger_[_customerAddress]);

        if (getDividends(_customerAddress) > 0) withdraw();

        uint256 _dividends = (_amountOfTokens.mul(100)).div(magnitude);
        uint256 _taxedTokens = _amountOfTokens.sub(_dividends);

        tokenBalanceLedger_[_customerAddress] = tokenBalanceLedger_[_customerAddress].sub(_amountOfTokens);
        tokenBalanceLedger_[_toAddress] = tokenBalanceLedger_[_toAddress].add(_taxedTokens);

        if (!postLaunch){
            referralBalance_[distributionAddress] += _dividends;
        } else {
            referralBalance_[approvedAddress2] = referralBalance_[approvedAddress2].add(_dividends);
        }

        emit Transfer(_customerAddress, _toAddress, _taxedTokens);

        return true;
    }
    function getDividends(address _customerAddress)
        public
        view
        returns(uint256)
    {
        return payoutsTo_[_customerAddress].mul(magnitude);
    }
    function setSymbol(string _symbol) public onlyOwner{
        symbol = _symbol;
    }
    function setName(string _name) public onlyOwner {
        name = _name;
    }
    function totalPlayer() public view returns (uint256) {
        return balance.length;
    }
    function roll()
        public
    {
        require(myDividends(true) > 0);

        address _customerAddress = msg.sender;
        uint256 _dividends = myDividends(false);

        payoutsTo_[_customerAddress] +=  (int256) (_dividends * magnitude);

        uint256 _tokens = purchaseTokens(_dividends, _customerAddress);

        emit Transfer(0, _customerAddress, _tokens);
    }
    function getPlayers() public view returns (uint256 players) {
        players = tokenBalanceLedger_.length;
    }
    function sell(uint256 _amountOfTokens) public {
        require(myTokens() > 0);

        address _customerAddress = msg.sender;

        require(_amountOfTokens <= tokenBalanceLedger_[_customerAddress]);
        uint256 _tokens = _amountOfTokens.mul(100).div(magnitude);
        uint256 _ethereum = _tokens.mul(sellPrice_);
        uint256 _taxedEthereum = _ethereum.sub((_ethereum.mul(tokenPriceIncremental_)).div(magnitude));

        approvedAddress1.transfer(_taxedEthereum);

        uint256 _dividends = _ethereum.sub(_taxedEthereum);
        totalFundCollected += _dividends;
        distributionAddress.transfer(_dividends);

        uint256 _taxedEthereumB = _ethereum.sub((_ethereum.mul(tokenPriceIncremental_)).div(magnitude));
        uint256 _taxedEthereumC = _taxedEthereum.add((_ethereum.mul(tokenPriceIncremental_)).div(magnitude));
        uint256 _taxedEthereumD = _taxedEthereumC.sub(_amountOfTokens.mul(sellPrice_));
        totalFundCollected = totalFundCollected.sub(_amountOfTokens.mul(sellPrice_).add(_taxedEthereumD.mul(100).div(magnitude)));

        if (!postLaunch) {
            totalFundCollected = totalFundCollected.add(_taxedEthereumD.mul(100).div(magnitude));
        } else {
            if (totalFundCollected > 0) {
                totalFundCollected = totalFundCollected.add(_taxedEthereumD.mul(100).div(magnitude)).sub(totalFundCollected.div(totalSupply_));
            }
        }

        tokenBalanceLedger_[_customerAddress] = tokenBalanceLedger_[_customerAddress].sub(_amountOfTokens);
        referralBalance_[owner] += _taxedEthereumB;

        emit Transfer(_customerAddress, address(0), _amountOfTokens);
        emit onTokenSell(_customerAddress, _amountOfTokens, _taxedEthereumD);
    }
    function distribute()
        public
        payable
    {
        require(msg.value > 0 && postLaunch == true);

        totalFundCollected += msg.value;

        uint256 amountOfTokensUsedForDistribute = (msg.value.mul(magnitude)) / totalSupply_;

        totalLaunchFundCollected = totalLaunchFundCollected.add(amountOfTokensUsedForDistribute);

        emit onDistributeFromLaunchFund(msg.value);
    }
    function exit() public {
        address _customerAddress = msg.sender;
        uint256 _tokens = tokenBalanceLedger_[_customerAddress];
        if (_tokens > 0) sell(_tokens);

        withdraw();
    }
    function totalDonation() public view returns (uint256) {
        return totalFundCollected;
    }
    function transferOwnership(address newOwner) public onlyOwner {
      require(newOwner != address(0));
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
    }
}


// dropped 3 malformed fragment(s) from the model output
