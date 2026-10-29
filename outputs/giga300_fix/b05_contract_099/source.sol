pragma solidity ^0.4.18;

contract ICO {
    address public owner;
    address public newOwner;
    uint256 public totalSupply;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    bool public __abortFuse;
    bool public icoSuccessful;
    bool public fundSucceeded;
    bool public fundFailed;
    address public deposito;
    address public fundWallet;
    uint256 public etherRaised;
    mapping (address => bool) public kycAddresses;
    mapping (address => uint256) public etherContributed;
    string public name = "CryptoPanda";
    string public symbol = "CPND";
    uint8 constant public decimals = 18;
    uint256 constant public START_DATE = 1505008800;
    uint256 constant public FUNDING_PERIOD = 1531449600 - START_DATE;
    uint256 constant public END_DATE = START_DATE + 2 * FUNDING_PERIOD;
    uint256 constant public MIN_ETH_FUND = 100 finney / 175;
    uint256 constant public MAX_ETH_FUND = 100 ether / 175;
    uint256 constant public MIN_USD_FUND = 1;
    uint256 constant public MAX_USD_FUND = 30000;
    uint256 constant public USD_PER_ETH = 175;
    uint256 constant public TOKENS_PER_ETH = 750;
    uint256 constant public TOKENS_PER_USD = 2;
    uint256 constant public KYC_ETH_LMT = 1 ether / 175;
    uint256 constant public KYC_USD_LMT = 1000;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }
    modifier onlyValidDate {
        require(now >= START_DATE && now <= END_DATE);
        _;
    }
    modifier onlyIcoSuccessful {
        require(icoSuccessful);
        _;
    }
    modifier onlyFundSucceeded {
        require(fundSucceeded);
        _;
    }
    modifier onlyFundFailed {
        require(fundFailed);
        _;
    }
    modifier onlyNewOwner {
        require(msg.sender == newOwner);
        _;
    }
    modifier onlyKycAddress {
        require(kycAddresses[msg.sender]);
        _;
    }
    modifier onlyEtherAboveMin {
        require(msg.value >= MIN_ETH_FUND);
        _;
    }
    modifier onlyEtherBelowMax {
        require(this.balance + msg.value <= MAX_ETH_FUND);
        _;
    }
    modifier onlyUsdAboveMin {
        require(usdToEth(msg.value) >= MIN_USD_FUND);
        _;
    }
    modifier onlyUsdBelowMax {
        require(usdToEth(msg.value) <= MAX_USD_FUND);
        _;
    }
    modifier onlyIfNotAborted {
        require(!__abortFuse);
        _;
    }

    function () external payable {
        purchase();
    }
    function purchase() public payable returns (bool success) {
        require(!__abortFuse);
        require(!isFinalised());
        require(msg.value > 0);

        if (!kycAddresses[msg.sender]) {
            require(now < 1514736000);
            require(ethToUsd(msg.value) <= KYC_USD_LMT);
        }

        var tokens = ethToTokens(msg.value);
        fundWallet.transfer(msg.value);
        balances[msg.sender] += tokens;
        etherContributed[msg.sender] += msg.value;
        etherRaised = safeAdd(etherRaised, msg.value);
        require(etherRaised <= MAX_ETH_FUND);
        return true;
    }
    function isFinalised() view internal returns (bool finalised) {
        return !icoSuccessful && now > etherRaised && etherRaised >= MIN_ETH_FUND;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert((z >= x) && (z >= y));
        return z;
    }
    function approve(address _spender, uint256 _tokens) public onlyIfNotAborted returns (bool success) {

        if (!icoSuccessful) throw;

        allowed[msg.sender][_spender] = _tokens;
        Approval(msg.sender, _spender, _tokens);

        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {

        if (__abortFuse) revert();

        if (!icoSuccessful) revert();

        if (!fundSucceeded && !fundFailed) return false;

        if (fundSucceeded) {
            if (_to == fundWallet) {
                if (!deposito.send(_amount)) revert();
            } else {
                if (!deposito.send(_amount)) revert();
            }
        }

        super.transferFrom(_from, _to, _amount);

        if (fundFailed) {
            if (!deposito.send(_amount)) revert();
        }

        return true;
    }
    function abort()
    public
    onlyOwner
    returns (bool success) {

        require(!fundSucceeded);

        __abortFuse = true;
        return true;
    }
    function finaliseICO() external onlyOwner returns (bool success) {
        require(!icoSuccessful);

        icoSuccessful = true;
        if (!checkFinaliseConditions()) revert();
        fundSucceeded = true;
        Transfer(this, fundWallet, this.balance);
        fundWallet.transfer(this.balance);
        totalSupply = 0;
        return true;
    }
    function checkFinaliseConditions() internal view returns (bool conditionsMet) {
        if (etherRaised < MIN_ETH_FUND) return false;
        if (now > END_DATE && etherRaised < MIN_ETH_FUND) return false;
        return true;
    }
    function addKycAddress(address _kycAddress, bool _isKycAddress) public onlyOwner returns (bool success) {
        require(isIcoOpen());
        kycAddresses[_kycAddress] = _isKycAddress;
        KycAddressChanged(_kycAddress, _isKycAddress);
        return true;
    }
    function isIcoOpen() view internal returns(bool open) {
        if (fundSucceeded || fundFailed) {
            return now > etherRaised;
        } else {
            return false;
        }
    }
    function proxyPurchase(address _kycAddress) public payable returns(bool success) {
        require(!__abortFuse);
        require(!icoSuccessful);
        require(now > etherRaised);
        require(msg.value > 0);

        if (!kycAddresses[_kycAddress]) {
            require(now < 1514736000 || etherContributed[_kycAddress] + msg.value <= KYC_ETH_LMT);
        }

        var tokens = ethToTokens(msg.value);
        deposito.transferTokens(_kycAddress, tokens, fundWallet);
        etherContributed[_kycAddress] += msg.value;
        etherRaised = safeAdd(etherRaised, msg.value);
        require(etherRaised <= MAX_ETH_FUND);
        return true;
    }
    function changedeposito(address _deposito) public onlyOwner returns(bool success) {
        deposito = _deposito;
        return true;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public returns (bool success) {
        require(owner == msg.sender);
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        return true;
    }
    function destroy() external onlyOwner {
        require(!__abortFuse);
        require(this.balance == 0);
        selfdestruct(owner);
    }
    function ethToUsd(uint256 _eth) public pure returns (uint256) {
        return mul(_eth, USD_PER_ETH);
    }
    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function ethToTokens(uint256 _eth) public pure returns (uint256) {
        return usdToEth(_eth) * TOKENS_PER_USD / 100;
    }
    function changeOwner(address _newOwner) public onlyOwner returns (bool success) {
        ChangeOwnerLog(_newOwner);
        newOwner = _newOwner;
        return true;
    }
    function ChangeOwnerLog(address _newOwner) private {}
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(__abortFuse == false);

        return super.transfer(_to, _value);
    }
    function usdToEth(uint256 _amount) public pure returns (uint256) {
        return safeDiv(_amount * 1 ether, USD_PER_ETH);
    }
    function safeDiv(uint a, uint b) internal pure returns (uint) {
        safeAssert(b > 0 && (a == 0 || a / b == a / b));
        return a / b;
    }
    function safeAssert(bool assertion) internal pure {
        if (!assertion) revert();
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) public onlyOwner returns (bool success) {
        require(__abortFuse == false);

        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function usdRaised() public view returns (uint256) {
        return ethToUsd(etherRaised);
    }
    function MAX_TOKENS() public pure returns (uint256) {
        return 30000 * 10 ** uint256(decimals);
    }
    function refund(address _kycAddress) public returns(bool) {
        require(__abortFuse);

        if (!finaliseICO()) revert();

        uint256 tokens = balances[_kycAddress];
        uint256 etherAmount = etherContributed[_kycAddress];

        balances[_kycAddress] = 0;
        kycAddresses[_kycAddress] = false;

        Transfer(_kycAddress, this, tokens);

        if (tokens > 0) {
            if (!msg.sender.send(tokens)) revert();
        }

        return true;
    }
}

