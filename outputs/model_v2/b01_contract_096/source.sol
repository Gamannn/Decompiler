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

contract AllstocksToken {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public _totalSupply;
    bool public isFinalized = false;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) nonces;
    string public constant name = "AllStocks Token";
    string public constant symbol = "ast";
    uint256 public constant decimals = 18;
    address public ethFundDeposit;
    bool public isActive = true;
    uint256 public fundingStartTime;
    uint256 public fundingEndTime;
    uint256 public allstocksFund;
    uint256 public tokenExchangeRate;
    uint256 public tokenCreationCap;
    uint256 public tokenCreationMin;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyPayloadSize(uint size) {
        require(msg.data.length >= size + 4);
        _;
    }
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyNewOwner() {
        require(msg.sender == newOwner);
        _;
    }
    modifier onlyActive() {
        require(isActive);
        _;
    }
    modifier onlyInactive() {
        require(!isActive);
        _;
    }
    modifier onlyBefore(uint timestamp) {
        require(now < timestamp);
        _;
    }
    modifier onlyAfter(uint timestamp) {
        require(now > timestamp);
        _;
    }
    modifier onlyDuringFundingPeriod() {
        require(now >= fundingStartTime && now <= fundingEndTime);
        _;
    }
    modifier onlyOutsideFundingPeriod() {
        require(now < fundingStartTime || now > fundingEndTime);
        _;
    }
    modifier onlyValidAddress(address addr) {
        require(addr != address(0));
        _;
    }
    modifier onlyValidAmount(uint amount) {
        require(amount > 0);
        _;
    }
    modifier onlyValidNonce(uint nonce) {
        require(nonce > nonces[msg.sender]);
        _;
    }
    modifier onlyValidEthValue(uint ethValue) {
        require(ethValue >= tokenCreationMin);
        _;
    }
    modifier onlyValidTokenAmount(uint tokenAmount) {
        require(tokenAmount >= tokenCreationMin);
        _;
    }
    modifier onlyValidTokenCreationCap(uint tokenCreationCap) {
        require(tokenCreationCap >= tokenCreationMin);
        _;
    }
    modifier onlyValidTokenExchangeRate(uint tokenExchangeRate) {
        require(tokenExchangeRate >= 1);
        _;
    }
    modifier onlyValidVaultFunds(uint vaultFunds) {
        require(vaultFunds >= tokenCreationMin);
        _;
    }
    modifier onlyValidTotalSupply(uint totalSupply) {
        require(totalSupply >= tokenCreationMin);
        _;
    }
    modifier onlyValidBalance(address addr, uint balance) {
        require(balance >= tokenCreationMin);
        _;
    }
    modifier onlyValidAllowance(address owner, address spender, uint allowance) {
        require(allowance >= tokenCreationMin);
        _;
    }
    modifier onlyValidTransfer(address from, address to, uint value) {
        require(value >= tokenCreationMin);
        _;
    }
    modifier onlyValidRefund(address investor, uint refundAmount) {
        require(refundAmount >= tokenCreationMin);
        _;
    }
    modifier onlyValidVersion(string version) {
        require(version == "1");
        _;
    }

    function () external payable {
        createTokens();
    }
    function createTokens() internal onlyActive onlyDuringFundingPeriod onlyValidEthValue(msg.value) {
        uint256 tokens = msg.value.mul(tokenExchangeRate);

        require(_totalSupply.add(tokens) <= tokenCreationCap);

        _totalSupply += tokens;
        balances[msg.sender] += tokens;
        allowed[msg.sender][owner] -= tokens;

        emit Transfer(this, msg.sender, tokens);
        emit Transfer(owner, 0, tokens);
    }
    function approve(address _spender, uint256 _value) public onlyActive returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _tokenExchangeRate, uint256 _allstocksFund) external onlyOwner onlyInactive onlyValidTokenExchangeRate(_tokenExchangeRate) onlyValidVaultFunds(_allstocksFund) {
        isActive = true;
        ethFundDeposit = msg.sender;
        balances[ethFundDeposit] += _allstocksFund;
        tokenExchangeRate = _tokenExchangeRate;
        allstocksFund = _allstocksFund;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply.sub(balances[address(0)]);
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyActive returns (bool) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function setRate(uint256 rate) external onlyOwner onlyInactive onlyValidTokenExchangeRate(rate) {
        tokenExchangeRate = rate;
    }
    function vaultFunds() external onlyOwner onlyInactive {
        require(_totalSupply < allstocksFund.add(tokenExchangeRate));

        ethFundDeposit.transfer(this.balance);
    }
    function finalize() external onlyOwner onlyInactive {
        require(_totalSupply >= allstocksFund.add(tokenExchangeRate));

        require(_totalSupply > 0);

        require(now >= fundingEndTime && _totalSupply < tokenCreationCap);

        isFinalized = true;

        ethFundDeposit.transfer(this.balance);
    }
    function version() public view returns (string) {
        return version;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public onlyNewOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) external onlyValidAddress(_to) onlyActive returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        require(isFinalized);
        return allowed[_owner][_spender];
    }
    function transferOwnership(address newOwner_) external onlyOwner {
        newOwner = newOwner_;
    }
}

// dropped 1 malformed fragment(s) from the model output
