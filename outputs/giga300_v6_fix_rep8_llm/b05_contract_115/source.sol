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

contract Token {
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
    string public name = "GrowthCoin";
    string public symbol = "GRW";
    uint8 constant public decimals = 18;
    uint256 constant public START_DATE = 1518144000;
    uint256 constant public FUNDING_PERIOD = 157783200;
    uint256 constant public END_DATE = START_DATE + FUNDING_PERIOD;
    uint256 constant public MIN_ETH_FUND = 10000000000000000;
    uint256 constant public MAX_ETH_FUND = 1000000000000000000000000000;
    uint256 constant public MIN_USD_FUND = 10000;
    uint256 constant public MAX_USD_FUND = 100000000;
    uint256 constant public USD_PER_ETH = 500;
    uint256 constant public TOKENS_PER_ETH = 1000;
    uint256 constant public TOKENS_PER_USD = 2;
    uint256 constant public KYC_ETH_LMT = 1000000000000000000;
    uint256 constant public KYC_USD_LMT = 10000;
    uint256 constant public MAX_TOKENS = 1000000000000000000000000000;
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
      require(etherContributed[msg.sender] != 0 && (!fundSucceeded() || fundFailed()));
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
    function purchase() internal onlyAborted onlyIfNotFinalised onlyBeforeEnd payable
    returns (bool success) {
      require(msg.value > 0);

      if (!kycAddresses[msg.sender]) {
        require(now >= START_DATE);
        require(etherContributed[msg.sender].add(msg.value) <= KYC_ETH_LMT);
      }

      uint256 tokens = ethToTokens(msg.value);
      transferTokens(deposito, msg.sender, tokens);
      etherContributed[msg.sender] = etherContributed[msg.sender].add(msg.value);
      etherRaised = etherRaised.add(msg.value);
      require(etherRaised <= MAX_USD_FUND);
      return true;
    }
    function transferTokens(address _from, address _to, uint256 _amount) internal {
      require(_to != address(0));
      require(_amount > 0 && balanceOf[_from] >= _amount);
      balanceOf[_from] = balanceOf[_from].sub(_amount);
      balanceOf[_to] = balanceOf[_to].add(_amount);
      emit Transfer(_from, _to, _amount);
    }
    function approve(address spender, uint256 value) public onlyAborted onlyActive returns (bool success) {
      return super.approve(spender, value);
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyAborted onlyActive returns (bool success) {
      require(_value <= allowance[_from][msg.sender]);

      allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);

      return super.transferFrom(_from, _to, _value);
    }
    function abort() external onlyOwner onlyActive returns (bool success) {
      __abortFuse = true;
      return true;
    }
    function finaliseICO() external onlyOwner onlyAborted onlyIfFundSucceeded returns (bool success) {
      icoSuccessful = true;
      emit Transfer(this, fundWallet, this.balance);
      fundWallet.transfer(this.balance);
      __abortFuse = false;
      return true;
    }
    function addKycAddress(address _addr, bool _approved) public onlyAborted onlyOwner onlyIfNotFinalised returns (bool success) {
      kycAddresses[_addr] = _approved;
      emit KycAddressAdded(_addr, _approved);
      return true;
    }
    function proxyPurchase(address beneficiary) external payable onlyAborted onlyIfNotFinalised onlyDuringFundingPeriod onlyIfKycApproved returns(bool success) {
      require(msg.value > 0);

      if (now < START_DATE) {
        etherContributed[beneficiary] = etherContributed[beneficiary].add(msg.value);
      } else {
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
    function fundSucceeded() public view returns (bool) {
      return (etherRaised >= MIN_ETH_FUND && !fundFailed());
    }
    function fundFailed() public view returns(bool) {
      return icoSuccessful && now > END_DATE && etherRaised < MIN_USD_FUND * 10**decimals;
    }
    function acceptOwnership() public onlyOwner onlyActive returns (bool success) {
      OwnershipTransferred(owner, newOwner);
      owner = newOwner;
      return true;
    }
    function destroy() external onlyOwner onlyAborted {
        require(this.balance == 0);
        selfdestruct(owner);
    }
    function ethToUsd(uint256 _eth) public view returns (uint256) {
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
        fundWallet.call(bytes4(keccak256("transfer(address,uint256)")), msg.sender, _value);
        require(fundWallet.call());
      }
      __abortFuse = false;
    }
    function usdToEth(uint256 _usdAmount) public view returns (uint256) {
      return _usdAmount.mul(10 ** uint256(decimals)).div(USD_PER_ETH);
    }
    function transferAnyERC20Token(address tokenAddress, uint tokens) public onlyOwner onlyAborted returns (bool success) {
      return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function usdRaised() public view returns (uint256) {
      return ethToUsd(etherRaised);
    }
    function refund(address _recipient) public onlyIfRefundable onlyAborted returns(bool success) {
      uint256 tokens = balanceOf[_recipient];
      uint256 etherAmount = etherContributed[_recipient];

      transfer(_recipient, tokens);

      etherContributed[_recipient] = 0;
      kycAddresses[_recipient] = false;

      Refunded(_recipient, tokens);

      if (tokens > 0) {
        _recipient.transfer(etherAmount);
      }

      __abortFuse = false;
      return true;
    }
    function Refunded(address indexed _recipient, uint256 _tokens) internal;
}


// dropped 1 malformed fragment(s) from the model output
