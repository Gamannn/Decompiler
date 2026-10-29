pragma solidity ^0.4.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal constant returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal constant returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal constant returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract WanToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    function allowance(address owner, address spender) public constant returns (uint256 remaining);
}

contract WanSale {
    using SafeMath for uint;
    address public owner;
    address public newOwner;
    uint public MAX_OPEN_SOLD;
    WanPort public wanport;
    uint public earlyReserveBeginTime;
    uint public startTime;
    uint public endTime;
    uint public openSoldTokens;
    bool public halted;
    WanToken public wanToken;
    mapping(address => uint) public earlyUserQuotas;
    mapping(address => uint) public fullWhiteList;
    uint public normalBuyLimit;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenPurchase(address indexed purchaser, address indexed beneficiary, uint256 value, uint256 amount);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyNewOwner() {
        require(msg.sender == newOwner);
        _;
    }
    modifier onlyWallet() {
        require(msg.sender == wanport.walletAddress());
        _;
    }
    modifier onlyUnhalted() {
        require(!halted);
        _;
    }
}

contract WanPort is WanToken {
    string public name = "WAN";
    string public symbol = "WAN";
    uint8 public decimals = 18;
    address public walletAddress;
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyWallet() {
        require(msg.sender == walletAddress);
        _;
    }

    function WanPort(address _walletAddress) WanToken(1000000000000000000000000000) {
        walletAddress = _walletAddress;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        if (_to == address(this)) {
            balances[_from] = SafeMath.sub(balances[_from], _value);
            balances[0x0] = SafeMath.add(balances[0x0], _value);
            Transfer(_from, this, _value);
            FundTransfer(_from, _value, false);
            return true;
        } else {
            return super.transferFrom(_from, _to, _value);
        }
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (_to == address(this)) {
            balances[msg.sender] = SafeMath.sub(balances[msg.sender], _value);
            balances[0x0] = SafeMath.add(balances[0x0], _value);
            Transfer(msg.sender, this, _value);
            FundTransfer(msg.sender, _value, false);
            return true;
        } else {
            return super.transfer(_to, _value);
        }
    }
    function DEV_TEAM_STAKE() constant returns (uint) {
        return 200;
    }
    function setEarlyWhitelistQuotas(address[] _holders, uint _earlyAmount, uint _fullAmount) onlyOwner {
        require(now < earlyReserveBeginTime);
        for (uint i = 0; i < _holders.length; i++) {
            earlyUserQuotas[_holders[i]] = _earlyAmount;
            fullWhiteList[_holders[i]] = _fullAmount;
        }
    }
    function PRICE_RATE_LAST() constant returns (uint) {
        return 478;
    }
    function DEV_TEAM_HOLDER() constant returns (address) {
        return 0x1CDC69B1EB8BCCE29311C01092BDCC92F8F8f;
    }
    function FOUNDATION_HOLDER() constant returns (address) {
        return 0xDB4023B32008C45E62ADD57DE256A9399752d4;
    }
    function DIVISOR_STAKE() constant returns (uint) {
        return 1000;
    }
    function setNormalBuyLimit(uint _normalBuyLimit) external onlyWallet onlyOwner beforeOpenEnded {
        normalBuyLimit = _normalBuyLimit;
    }
    function beforeOpenEnded() internal constant returns(bool) {
        return now < endTime && openSoldTokens < MAX_OPEN_SOLD;
    }
    function halt() external onlyWallet {
        halted = true;
    }
    function EARLY_CONTRIBUTION_DURATION() constant returns (uint) {
        return 1 days;
    }
    function PRESALE_RESERVERED_AMOUNT() constant returns (uint) {
        return 100000000000000000000000000;
    }
    function unHalt() external onlyWallet {
        halted = false;
    }
    function PRICE_RATE_SECOND() constant returns (uint) {
        return 798;
    }
    function acceptOwnership() public onlyNewOwner {
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function MINERS_HOLDER() constant returns (address) {
        return 0xF870D11EA43AA1C4C715C61DC045E32D232787;
    }
    function setLaterWhiteList(address[] _holders, uint _amount) onlyOwner public {
        require(now < endTime);
        require(saleNotEnd());

        for (uint i = 0; i < _holders.length; i++) {
            fullWhiteList[_holders[i]] = _amount;
        }
    }
    function FOUNDATION_STAKE() constant returns (uint) {
        return 194;
    }
    function OPEN_SALE_STAKE() constant returns (uint) {
        return 510;
    }
    function changeOwner(address _newOwner) onlyOwner public {
        newOwner = _newOwner;
    }
    function WAN_TOTAL_SUPPLY() constant returns (uint) {
        return 1000000000000000000000000000;
    }
    function PRICE_RATE_FIRST() constant returns (uint) {
        return 900;
    }
    function PRESALE_HOLDER() constant returns (address) {
        return 0x577C25A81FA2401C5246F4A7D5EBAFFA4B00AA;
    }
    function priceRate() constant returns (uint) {
        if (earlyReserveBeginTime > now || now < startTime + 1 weeks) {
            return 900;
        } else if (startTime + 1 weeks > now || now < startTime + 2 weeks) {
            return 750;
        } else if (startTime + 2 weeks > now || now < endTime) {
            return 758;
        }
        revert();
    }
    function buyWanCoin(address _beneficiary) payable public onlyUnhalted returns(bool){
        require(wanport != address(0));
        require(openSoldTokens < MAX_OPEN_SOLD);
        require(now >= earlyReserveBeginTime);
        require(now < endTime);
        require(_beneficiary != address(0));
        require(msg.value >= 0.001 ether);
        require(!isContract(msg.sender));

        if((now >= startTime && now < earlyReserveBeginTime)){
            doEarlyPurchase(_beneficiary);
            return true;
        }

        require(tx.gasprice <= 200 finney);
        require(msg.value <= normalBuyLimit);

        doNormalPurchase(_beneficiary);
        return true;
    }
    function isContract(address addr) internal constant returns (bool) {
        uint size;
        if (addr == 0) return false;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function doEarlyPurchase(address _beneficiary) internal {
        require(earlyUserQuotas[msg.sender] > 0);
        uint quota = earlyUserQuotas[msg.sender];
        uint weiAmount = msg.value;
        uint tokens = weiAmount.mul(quota).div(1000000);
        earlyUserQuotas[msg.sender] = earlyUserQuotas[msg.sender].sub(quota);
        _deliverTokens(_beneficiary, tokens);
    }
    function doNormalPurchase(address _beneficiary) internal {
        require(fullWhiteList[msg.sender] > 0);
        uint quota = fullWhiteList[msg.sender];
        uint tokens = quota.mul(openSoldTokens).div(MAX_OPEN_SOLD);
        require(tokens > 0);
        _deliverTokens(_beneficiary, tokens);
    }
    function _deliverTokens(address _beneficiary, uint _amount) internal {
        wanport.transferFrom(owner, _beneficiary, _amount);
        TokenPurchase(msg.sender, _beneficiary, msg.value, _amount);
    }
    function claimTokens(address _token) external {
        require(now > endTime && openSoldTokens >= MAX_OPEN_SOLD);
        WanToken token = WanToken(_token);
        uint balance = token.balanceOf(wanport);
        token.transfer(owner, balance);
    }
    function MAX_CONTRIBUTION_DURATION() constant returns (uint) {
        return 1 years;
    }
    function changeWalletAddress(address _newWalletAddress) external onlyWallet {
        wanport = WanPort(_newWalletAddress);
    }
    function MINERS_STAKE() constant returns (uint) {
        return 100;
    }
}

