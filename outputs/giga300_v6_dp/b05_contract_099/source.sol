pragma solidity ^0.4.18;

interface ERC20Interface { function transfer(address to, uint256 value) external returns (bool); }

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

contract Token {
    event Refunded(address indexed _contributor, uint256 indexed tokens);
    event KycAddressAdded(address indexed _address, bool indexed approved);
    using SafeMath for uint256;
    bool public __abortFuse = false;
    uint256 public totalSupply = 0;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    bool public __abortFuse = false;
    bool public icoSuccessful = false;
    address public owner;
    address public newOwner;
    uint256 public etherRaised = 0;
    mapping (address => bool) public kycAddresses;
    mapping (address => uint256) public etherContributed;
    string public name = "GigaHorse";
    string public symbol = "GH";
    uint8 constant public decimals = 18;
    uint256 constant public START_DATE = 1518144000;
    uint256 constant public FUNDING_PERIOD = 157783200;
    uint256 constant public END_DATE = START_DATE + FUNDING_PERIOD;
    uint256 constant public MIN_ETH_FUND = 10**18;
    uint256 constant public MAX_ETH_FUND = 10**18*1000000000000000000;
    uint256 constant public MIN_USD_FUND = 1;
    uint256 constant public MAX_USD_FUND = 100000000000000000000;
    uint256 constant public USD_PER_ETH = 400;
    uint256 constant public TOKENS_PER_ETH = 750;
    uint256 constant public TOKENS_PER_USD = 2;
    uint256 constant public KYC_ETH_LMT = 10**18*1000000000000000000;
    uint256 constant public KYC_USD_LMT = 50000;
    uint256 constant public MAX_TOKENS = 100000000000000000000000000;
    address public deposito;
    address public fundWallet;
    uint256 public END_DATE;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyNewOwner() {
      require(msg.sender == newOwner);
      _;
    }
    modifier onlyAborted() {
      require(__abortFuse);
      _;
    }
    modifier onlyActive() {
      require(!__abortFuse);
      _;
    }
    modifier onlyAfterStart() {
      require(now > START_DATE);
      _;
    }
    modifier onlyBeforeEnd() {
      require(now < END_DATE);
      _;
    }
    modifier onlyDuringFundingPeriod() {
      require(now > START_DATE && now < END_DATE);
      _;
    }
    modifier onlyIfFundSucceeded() {
      require(fundSucceeded());
      _;
    }
    modifier onlyIfFundFailed() {
      require(fundFailed());
      _;
    }
    modifier onlyIfNotFinalised() {
      require(!fundSucceeded() && !fundFailed());
      _;
    }
    modifier onlyIfRefundable() {
      require(etherContributed[msg.sender] != 0 && !fundSucceeded() && fundFailed());
      _;
    }
    modifier onlyIfNotRefundable() {
      require(etherContributed[msg.sender] == 0 || fundSucceeded() || !fundFailed());
      _;
    }
    modifier onlyIfKycApproved() {
      require(kycAddresses[msg.sender]);
      _;
    }
    modifier onlyIfKycRejected() {
      require(!kycAddresses[msg.sender]);
      _;
    }

    function () external payable {
      purchase();
    }
    function purchase() internal onlyActive onlyIfNotFinalised onlyDuringFundingPeriod
    onlyIfKycApproved {
      require(msg.value > 0);

      if (!kycAddresses[msg.sender]) {
        require(now >= START_DATE);
        require(etherContributed[msg.sender].add(msg.value) <= KYC_ETH_LMT);
      }

      uint256 tokens = ethToTokens(msg.value);
      transfer(deposito, tokens);
      etherContributed[msg.sender] = etherContributed[msg.sender].add(msg.value);
      etherRaised = etherRaised.add(msg.value);
      require(etherRaised <= MAX_ETH_FUND);
      return true;
    }
    function approve(address spender, uint256 value) public onlyAborted onlyActive returns (bool success) {
      return super.approve(spender, value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyAborted onlyActive returns (bool success) {
      require(_value <= allowance[_from][msg.sender]);

      allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);

      return _transfer(_from, _to, _value);
    }
    function _transfer(address _from, address _to, uint _value) internal returns (bool success) {
      require(balanceOf[_from] >= _value);
      emit Transfer(_from, _to, _value);

      balanceOf[_from] = balanceOf[_from].sub(_value);
      balanceOf[_to] = balanceOf[_to].add(_value);

      return true;
    }
    function abort() external onlyOwner onlyActive returns (bool success) {
      __abortFuse = true;
      return true;
    }
    function finaliseICO() external onlyOwner onlyIfNotFinalised returns (bool success) {
      __abortFuse = true;
      require(fundSucceeded());

      icoSuccessful = true;

      FundWalletTransfered(fundWallet, this.balance);

      fundWallet.transfer(this.balance);

      __abortFuse = false;
      return true;
    }
    function FundWalletTransfered(address _to, uint256 _amount) internal view returns (string) {
      return "Event triggered when funds are transferred to the fund wallet.";
    }
    function addKycAddress(address _address, bool approved) public onlyAborted onlyOwner onlyIfNotFinalised returns (bool success) {
      kycAddresses[_address] = approved;
      emit KycAddressAdded(_address, approved);
      return true;
    }
    function proxyPurchase(address beneficiary) public payable onlyAborted onlyIfNotFinalised onlyDuringFundingPeriod onlyIfKycApproved returns(bool success) {
      require(msg.value > 0);

      if (!kycAddresses[beneficiary]) {
        require(now >= START_DATE);
        require(etherContributed[beneficiary].add(msg.value) <= KYC_ETH_LMT);
      }

      uint256 tokens = ethToTokens(msg.value);
      transferFrom(deposito, beneficiary, tokens);
      etherContributed[beneficiary] = etherContributed[beneficiary].add(msg.value);
      etherRaised = etherRaised.add(msg.value);
      require(etherRaised <= MAX_ETH_FUND);
      return true;
    }
    function changedeposito(address _deposito) external onlyAborted onlyOwner returns (bool success) {
      deposito = _deposito;
      return true;
    }
    function fundSucceeded() public view returns(bool) {
      return (!fundFailed() && etherRaised >= MIN_USD_FUND);
    }
    function fundFailed() public view returns(bool) {
      return icoSuccessful && now > END_DATE && etherRaised < MIN_USD_FUND;
    }
    function acceptOwnership() public onlyAborted onlyNewOwner returns (bool success) {
      emit OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      return true;
    }
    function destroy() external onlyOwner onlyIfNotFinalised {
        require(this.balance == 0);
        selfdestruct(owner);
    }
    function ethToUsd(uint256 _eth) public view returns (uint256) {
      return _eth.mul(USD_PER_ETH);
    }
    function ethToTokens(uint256 _eth) public view returns (uint256) {
      return ethToTokensInternal(_eth).mul(TOKENS_PER_ETH).div(1000).div(100);
    }
    function ethToTokensInternal(uint256 _eth) internal view returns (uint256) {
      return _eth.mul(USD_PER_ETH);
    }
    function changeOwner(address _newOwner) public onlyAborted onlyOwner returns (bool success) {
      OwnershipTransferred(owner, _newOwner);
      owner = _newOwner;
      return true;
    }
    function transfer(address _to, uint256 _value) public onlyActive returns (bool success) {
      __abortFuse = true;
      require(icoSuccessful);
      success = super.transfer(_to, _value);
      if (_to == newOwner) {
        newOwner.call(bytes4(keccak256("acceptOwnership")));
      }
      __abortFuse = false;
    }
    function usdToEth(uint256 _usdAmount) public view returns (uint256) {
      return _usdAmount.mul(10**decimals).div(USD_PER_ETH);
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner onlyAborted returns (bool success) {
      return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function usdRaised() public view returns (uint256) {
      return ethToUsd(etherRaised);
    }
    function refund(address _contributor) public onlyIfRefundable onlyIfNotFinalised returns(bool success) {
      uint256 tokens = balanceOf[_contributor];
      uint256 etherAmount = etherContributed[_contributor];

      __transfer(_contributor, fundWallet, tokens);

      etherContributed[_contributor] = 0;
      kycAddresses[_contributor] = false;

      Refunded(_contributor, tokens);

      if(tokens > 0) {
        _contributor.transfer(etherAmount);
      }

      __abortFuse = true;
      return true;
    }
    function __transfer(address _from, address _to, uint256 _value) internal returns(bool success) {
      require(balanceOf[_from] >= _value);
      emit Transfer(_from, _to, _value);
      if (_value != 0) {
        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
      }
      return true;
    }
}

