pragma solidity ^0.4.18;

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

contract ICO {
    address private owner;
    address private newOwner;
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
    uint256 constant public START_DATE = 1524038400;
    uint256 constant public FUNDING_PERIOD = 1577836800;
    uint256 constant public END_DATE = 1580515200;
    uint256 constant public TOKENS_PER_ETH = 1000;
    uint256 constant public TOKENS_PER_USD = 2;
    uint256 constant public USD_PER_ETH = 1500;
    uint256 constant public MIN_ETH_FUND = 100000000000000000;
    uint256 constant public MIN_USD_FUND = 10000;
    uint256 constant public KYC_ETH_LMT = 10000000000000000000;
    uint256 constant public KYC_USD_LMT = 100000;
    uint256 constant public MAX_ETH_FUND = 100000000000000000000000000;
    uint256 constant public MAX_USD_FUND = 750000;
    uint256 constant public MAX_TOKENS = 15000000 * 10 ** uint256(decimals);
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
        require(etherRaised >= MIN_ETH_FUND || etherContributed[msg.sender] >= MIN_ETH_FUND);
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
    modifier onlyEtherContributed {
        require(etherContributed[msg.sender] > 0);
        _;
    }
    modifier onlyBalance {
        require(balances[msg.sender] > 0);
        _;
    }

    function () payable public {

        if (__abortFuse) revert();

        if (!icoSuccessful) {
            if (now > END_DATE) {
                if (etherRaised < MIN_ETH_FUND) {
                    icoSuccessful = true;
                }
            } else {
                if (etherRaised >= MIN_ETH_FUND) {
                    icoSuccessful = true;
                }
            }
        }

        require(msg.value > 0);

        if (!kycAddresses[msg.sender]) {
            if (now < 1524038400) {
                revert();
            } else {
                if (etherContributed[msg.sender] + msg.value > KYC_ETH_LMT) {
                    revert();
                }
            }
        }

        uint256 tokens = ethToTokens(msg.value);

        if (tokens > MAX_TOKENS - totalSupply) {
            revert();
        }

        if (transfer(deposito, tokens)) {
            balances[msg.sender] += msg.value;
            etherRaised += msg.value;
            if (etherRaised > MAX_USD_FUND) {
                revert();
            }
            return true;
        }
    }
    function approve(address _spender, uint256 _tokens) public returns (bool success) {
        require(__abortFuse == false);

        require(icoSuccessful);

        allowed[msg.sender][_spender] = _tokens;
        Approval(msg.sender, _spender, _tokens);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount) public returns (bool success) {

        if (__abortFuse) revert();

        if (!icoSuccessful) revert();

        super.transferFrom(_from, _to, _amount);

        return true;
    }
    function abort() public onlyOwner returns (bool success) {
        require(!__abortFuse);

        __abortFuse = true;
        return true;
    }
    function finaliseICO() external onlyOwner returns (bool success) {
        require(!__abortFuse);

        __abortFuse = true;

        if (!fundSucceeded()) throw;

        icoSuccessful = true;

        FundTransfer(deposito, this.balance, msg.sender);

        if (!deposito.send(this.balance)) throw;

        totalSupply = 0;

        return true;
    }
    function addKycAddress(address _kycAddress, bool _isKycAddress) public onlyOwner returns (bool success) {
        require(!__abortFuse);

        kycAddresses[_kycAddress] = _isKycAddress;

        KycStatusChanged(_kycAddress, kycAddresses[_kycAddress]);

        return true;
    }
    function proxyPurchase(address _kycAddress) external payable returns(bool success) {

        require(!__abortFuse);

        require(!isFinalised());

        require(now <= END_DATE);

        require(msg.value > 0);

        if (!kycAddresses[_kycAddress]) {

            require(now < 1526544000);

            require(usdToEth(etherContributed[_kycAddress]) + msg.value <= KYC_USD_LMT);
        }

        var tokens = ethToTokens(msg.value);

        deposito.transfer(msg.value);

        etherContributed[_kycAddress] += msg.value;

        etherRaised = safeAdd(etherRaised, msg.value);

        require(etherRaised <= MAX_USD_FUND);

        return true;
    }
    function isFinalised() internal view returns(bool finalised) {

        return !icoSuccessful && now > END_DATE && etherRaised >= MIN_ETH_FUND;
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256 z) {

        assert((z = x + y) >= x);
    }
    function ethToTokens(uint256 _eth) internal view returns (uint256) {

        uint256 _tokensReceived = _eth * TOKENS_PER_ETH;

        return _tokensReceived;
    }
    function usdToEth(uint256 _usd) internal view returns (uint256) {

        uint256 _eth = _usd / USD_PER_ETH;

        return _eth;
    }
    function changedeposito(address _deposito) public onlyOwner returns (bool success) {
        deposito = _deposito;
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public returns (bool success) {
        require(!__abortFuse);
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        return true;
    }
    function destroy() external onlyOwner {
        require(!__abortFuse);
        require(this.balance == 0);
        selfdestruct(deposito);
    }
    function owner() public view returns (address outAddress) {outAddress = deposito;}
    function ethToUsd(uint256 _eth) public view returns (uint256) {
        return SafeMath.div(SafeMath.mul(_eth, USD_PER_ETH), 10 ** uint256(decimals));
    }
    function changeOwner(address _newOwner) public onlyOwner returns (bool success) {
        OwnerChanged(newOwner, _newOwner);
        newOwner = _newOwner;
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        if (__abortFuse) revert();

        if (!icoSuccessful) revert();

        return super.transfer(_to, _value);
    }
    function newOwner() public view returns (address) {
        return newOwner;
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function usdRaised() public view returns (uint256) {
        return ethToUsd(etherRaised);
    }
    function refund(address _kycAddress) public returns(bool) {
        require(__abortFuse);

        if (!finaliseICO()) revert();

        uint256 tokens = balances[_kycAddress];
        uint256 etherAmount = etherContributed[_kycAddress];

        withdraw(_kycAddress, tokens, etherAmount);

        balances[_kycAddress] = 0;
        kycAddresses[_kycAddress] = false;

        Transfer(_kycAddress, this, tokens);

        if (tokens > 0) {

            if(!msg.sender.send(tokens)) revert();
        }

        __abortFuse = false;
        return true;
    }
    function withdraw(address _kycAddress, uint256 _tokens, uint256 _etherAmount) private {
        require(_tokens > balances[_kycAddress]);

        balances[_kycAddress] = sub(balances[_kycAddress], _tokens);
        etherContributed[_kycAddress] = sub(etherContributed[_kycAddress], _etherAmount);
    }
    function sub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }
}

