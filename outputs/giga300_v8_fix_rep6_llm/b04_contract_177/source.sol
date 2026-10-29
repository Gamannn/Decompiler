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

contract FIDEToken {
    using SafeMath for uint256;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    string public constant name = "FIDERATE";
    string public constant symbol = "LIPS";
    uint256 public constant decimals = 0;
    address public ethFundDeposit;
    address public tokenFundDeposit;
    bool public isFinalized = false;
    uint256 public fundingStartBlock;
    uint256 public fundingEndBlock;
    uint256 public crowdsaleSupply;
    uint256 public tokenExchangeRate;
    uint256 public tokenCrowdsaleCap;
    uint256 public constant tokenCreationCap = 1000000000000000000000000000;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyEthFundDeposit() {
      require(msg.sender == ethFundDeposit);
      _;
    }
    modifier onlyTokenFundDeposit() {
      require(msg.sender == tokenFundDeposit);
      _;
    }
    modifier onlyAfterFunding() {
      require(block.number > fundingEndBlock);
      _;
    }
    modifier onlyBeforeFunding() {
      require(block.number < fundingEndBlock);
      _;
    }
    modifier onlyWhileFunding() {
      require(block.number >= fundingStartBlock && block.number <= fundingEndBlock);
      _;
    }
    modifier onlyNotFinalized() {
      require(!isFinalized);
      _;
    }
    modifier onlyFinalized() {
      require(isFinalized);
      _;
    }

    function () payable external onlyNotFinalized onlyBeforeFunding {
      require(msg.value > 0);

      uint256 tokensToMint = msg.value.mul(tokenExchangeRate);
      crowdsaleSupply = crowdsaleSupply.add(tokensToMint);
      require(tokenCrowdsaleCap >= crowdsaleSupply);

      balances[msg.sender] = balances[msg.sender].add(tokensToMint);
      balances[tokenFundDeposit] = balances[tokenFundDeposit].sub(tokensToMint);

      Transfer(msg.sender, this, tokensToMint);
    }
    function finalize(uint256 weiAmount) external onlyFinalized {
      isFinalized = true;
      require(weiAmount < this.balance);
      ethFundDeposit.transfer(weiAmount);
    }
    function approve(address _spender, uint256 _amount) returns (bool success) {
      allowed[msg.sender][_spender] = _amount;
      Approval(msg.sender, _spender, _amount);
      return true;
    }
    function transferFrom(
      address _from,
      address _to,
      uint256 _amount
    ) returns (bool success) {
      if (balances[_from] >= _amount
      && allowed[_from][msg.sender] >= _amount
      && _amount > 0) {
        balances[_to] += _amount;
        balances[_from] -= _amount;
        allowed[_from][msg.sender] -= _amount;
        Transfer(_from, _to, _amount);
        return true;
      } else {
        return false;
      }
    }
    function checkContractBalance() external constant returns (uint256) {
      return this.balance;
    }
    function version() external constant returns (string) {
      return name;
    }
    function balanceOf(address _owner) constant returns (uint256 balance) {
      return balances[_owner];
    }
    function transfer(address _to, uint256 _amount) returns (bool success) {
      if (balances[msg.sender] >= _amount && _amount > 0) {
        balances[msg.sender] -= _amount;
        balances[_to] += _amount;
        Transfer(msg.sender, _to, _amount);
        return true;
      } else {
        return false;
      }
    }
    function updateParams(
      uint256 newFundingStartBlock,
      uint256 newFundingEndBlock,
      uint256 newCrowdsaleSupply,
      uint256 newTokenExchangeRate
    ) external
    onlyBeforeFunding
    onlyNotFinalized
    {
      crowdsaleSupply = newCrowdsaleSupply;
      tokenExchangeRate = newTokenExchangeRate;
      fundingStartBlock = newFundingStartBlock;
      fundingEndBlock = newFundingEndBlock;
    }
    function createTokens()
    public
    payable
    onlyNotFinalized
    onlyBeforeFunding
    {
      require(msg.value > 0);

      uint256 tokensToIssue = msg.value.mul(tokenExchangeRate);
      crowdsaleSupply = crowdsaleSupply.add(tokensToIssue);
      require(tokenCrowdsaleCap >= crowdsaleSupply);

      balances[msg.sender] = balances[msg.sender].add(tokensToIssue);
      balances[tokenFundDeposit] = balances[tokenFundDeposit].sub(tokensToIssue);

      Transfer(msg.sender, tokenFundDeposit, tokensToIssue);
    }
    function allowance(address _owner, address _spender) constant returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
}