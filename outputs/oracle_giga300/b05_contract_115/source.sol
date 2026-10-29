pragma solidity ^0.4.18;

library SafeMath {
    function add(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        require(c >= a);
    }
    function sub(uint a, uint b) internal pure returns (uint c) {
        require(b <= a);
        c = a - b;
    }
    function mul(uint a, uint b) internal pure returns (uint c) {
        c = a * b;
        require(a == 0 || c / a == b);
    }
    function div(uint a, uint b) internal pure returns (uint c) {
        require(b > 0);
        c = a / b;
    }
}

interface Notify
{
    event Notified(address indexed _from, uint indexed _amount);

    function notify(address _from, uint _amount) public returns (bool);
}

contract mdbToken {
    using SafeMath for uint;
    bool __reMutex;
    uint public totalSupply;
    string public symbol;
    mapping (address => uint) balances;
    mapping (address => mapping (address => uint)) allowed;
    bool public __abortFuse = true;
    bool public icoSuccessful;
    uint8 public constant decimals = 18;
    address public newOwner;
    address public deposito;
    uint public etherRaised;
    mapping (address => bool) public kycAddresses;
    mapping (address => uint) public etherContributed;
    string public           name            = "USPAT7493279 loansyndicate";
    address public          owner           = 0xB353cF41A0CAa38D6597A7a1337debf0b09dd8ae;
    address public           fundWallet      = 0xb6cEC5dd8c3A7E1892752a5724496c22ef6d0A37;
    uint public constant    TOKENS_PER_USD  = 2;
    uint public constant    USD_PER_ETH     = 500;
    uint public constant    MIN_USD_FUND    = 100000;
    uint public constant    MAX_USD_FUND    = 5000000;
    uint public constant    KYC_USD_LMT     = 15000;
    uint public constant    MAX_TOKENS      = 10000000;
    uint public constant    START_DATE      = 1523465678;
    uint public constant    FUNDING_PERIOD  = 180 days;
    uint public constant TOKENS_PER_ETH = TOKENS_PER_USD * USD_PER_ETH;
    uint public constant MIN_ETH_FUND   = 1 ether * MIN_USD_FUND / USD_PER_ETH;
    uint public constant MAX_ETH_FUND   = 1 ether * MAX_USD_FUND / USD_PER_ETH;
    uint public constant KYC_ETH_LMT    = 1 ether * KYC_USD_LMT  / USD_PER_ETH;
    uint public END_DATE  = START_DATE + FUNDING_PERIOD;
    event Transfer(
    address indexed _from,
    address indexed _to,
    uint256 _amount);
    event Approval(
    address indexed _owner,
    address indexed _spender,
    uint256 _amount);
    event KYCAddress(address indexed _addr, bool indexed _kyc);
    event Refunded(address indexed _addr, uint indexed _value);
    event ChangedOwner(address indexed _from, address indexed _to);
    event ChangeOwnerTo(address indexed _to);
    event FundsTransferred(address indexed _wallet, uint indexed _value);
    modifier preventReentry() {
        require(!__reMutex);
        __reMutex = true;
        _;
        delete __reMutex;
    }
    modifier noReentry() {
        require(!__reMutex);
        _;
    }
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function ()
        payable
    {

        proxyPurchase(msg.sender);
    }
    function approve(address _spender, uint _amount)
        public
        noReentry
        returns (bool)
    {

        require(icoSuccessful);
        super.approve(_spender, _amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint _amount)
        public
        preventReentry
        returns (bool)
    {

        require(icoSuccessful);
        super.transferFrom(_from, _to, _amount);

        if (_to == deposito)

            require(Notify(deposito).notify(msg.sender, _amount));
        return true;
    }
    function abort()
        public
        noReentry
        onlyOwner
        returns (bool)
    {
        require(!icoSuccessful);
        delete __abortFuse;
        return true;
    }
    function finaliseICO()
        public
        onlyOwner
        preventReentry()
        returns (bool)
    {
        require(fundSucceeded());

        icoSuccessful = true;

        FundsTransferred(fundWallet, this.balance);
        fundWallet.transfer(this.balance);
        return true;
    }
    function addKycAddress(address _addr, bool _kyc)
    public
        noReentry
        onlyOwner
        returns (bool)
    {
       require(!fundFailed());

        kycAddresses[_addr] = _kyc;
        KYCAddress(_addr, _kyc);
      return true;
    }
    function proxyPurchase(address _addr)
        payable
        noReentry
        returns (bool)
    {
        require(!fundFailed());
        require(!icoSuccessful);
        require(now <= END_DATE);
        require(msg.value > 0);

        if(!kycAddresses[_addr])
        {
            require(now >= START_DATE);
            require((etherContributed[_addr].add(msg.value)) <= KYC_ETH_LMT);
        }

        uint tokens = ethToTokens(msg.value);

        xfer(fundWallet, _addr, tokens);

        etherContributed[_addr] = etherContributed[_addr].add(msg.value);

        etherRaised = etherRaised.add(msg.value);

        require(etherRaised <= MAX_ETH_FUND);

        return true;
    }
    function xfer(address _from, address _to, uint _amount)
        internal
        returns (bool)
    {
        require(_amount <= balances[_from]);

        Transfer(_from, _to, _amount);

        if(_amount == 0) return true;

        balances[_from] = balances[_from].sub(_amount);
        balances[_to]   = balances[_to].add(_amount);

        return true;
    }
    function changedeposito(address _addr)
        public
        noReentry
        onlyOwner
        returns (bool)
    {
        deposito = _addr;
        return true;
    }
    function fundSucceeded() public constant returns (bool)
    {
        return !fundFailed()
            && etherRaised >= MIN_ETH_FUND;
    }
    function fundFailed() public constant returns (bool)
    {
        return !__abortFuse
            || (now > END_DATE && etherRaised < MIN_ETH_FUND);
    }
    function balanceOf(address _addr)
        public
        constant
        returns (uint)
    {
        return balances[_addr];
    }
    function acceptOwnership()
        public
        noReentry
        returns (bool)
    {
        require(msg.sender == newOwner);
        ChangedOwner(owner, newOwner);
        owner = newOwner;
        return true;
    }
    function destroy()
        public
        noReentry
        onlyOwner
    {
        require(!__abortFuse);
        require(this.balance == 0);
        selfdestruct(owner);
    }
    function ethToUsd(uint _wei) public constant returns (uint)
    {
        return USD_PER_ETH.mul(_wei).div(1 ether);
    }
    function ethToTokens(uint _wei) public constant returns (uint)
    {
        uint usd = ethToUsd(_wei);

                 uint bonus =
             usd >= 2000000 ? 35 :
             usd >= 500000  ? 30 :
             usd >= 100000  ? 20 :
             usd >= 25000   ? 15 :
             usd >= 10000   ? 10 :
             usd >= 5000    ? 5  :
             usd >= 1000    ? 1  :
                                0;

        return _wei.mul(TOKENS_PER_ETH).mul(bonus + 100).div(100);
    }
    function changeOwner(address _newOwner)
        public
        noReentry
        onlyOwner
        returns (bool)
    {
        ChangeOwnerTo(_newOwner);
        newOwner = _newOwner;
        return true;
    }
    function transfer(address _to, uint _amount)
        public
        preventReentry
        returns (bool)
    {

        require(icoSuccessful);
        super.transfer(_to, _amount);

        if (_to == deposito)

            require(Notify(deposito).notify(msg.sender, _amount));
        return true;
    }
    function usdToEth(uint _usd) public constant returns (uint)
    {
        return _usd.mul(1 ether).div(USD_PER_ETH);
    }
    function transferAnyERC20Token(address tokenAddress, uint amount)
        public
        onlyOwner
        preventReentry
        returns (bool)
    {
        require(ERC20Token(tokenAddress).transfer(owner, amount));
        return true;
    }
    function allowance(address _owner, address _spender)
        public
        constant
        returns (uint)
    {
        return allowed[_owner][_spender];
    }
    function usdRaised() public constant returns (uint)
    {
        return ethToUsd(etherRaised);
    }
    function refund(address _addr)
        public
        preventReentry()
        returns (bool)
    {
        require(fundFailed());

        uint value = etherContributed[_addr];

        xfer(_addr, fundWallet, balances[_addr]);

        delete etherContributed[_addr];
        delete kycAddresses[_addr];

        Refunded(_addr, value);
        if (value > 0) {
            _addr.transfer(value);
        }
        return true;
    }
}

