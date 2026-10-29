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
    bool public isFinalized = false;
    uint256 public _totalSupply;
    bool public isActive = true;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) balances;
    string public constant name = "Allstocks Token";
    string public constant symbol = "ast";
    uint256 public constant decimals = 18;
    address public ethFundDeposit;
    bool private locked = false;
    uint256 public fundingStartTime;
    uint256 public fundingEndTime;
    uint256 public allstocksFund;
    uint256 public tokenExchangeRate;
    uint256 public tokenCreationCap;
    uint256 public tokenCreationMin;
    string public constant version = 'v1';
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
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
    modifier onlyWhenOpen() {
      require(now >= fundingStartTime && now <= fundingEndTime);
      _;
    }
    modifier onlyVaultFunds() {
      require(msg.sender == ethFundDeposit);
      _;
    }
    modifier onlyUnlocked() {
      require(!locked);
      _;
    }
    modifier onlyLocked() {
      require(locked);
      _;
    }

    function () payable public {
      createTokens();
    }
    function createTokens() internal onlyActive onlyWhenOpen payable {
      require(msg.value > 0);

      uint256 tokens = msg.value.mul(tokenExchangeRate);
      uint256 checkedSupply = _totalSupply.add(tokens);

      require(checkedSupply <= tokenCreationCap);

      _totalSupply = checkedSupply;
      balanceOf[msg.sender] += tokens;
      balances[msg.sender] = balances[msg.sender].add(msg.value);

      emit Transfer(msg.sender, address(this), tokens);
      emit Transfer(0x0, owner, _totalSupply);
    }
    function approve(address _spender, uint256 _value) public onlyActive returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _fundingStartTime, uint256 _fundingEndTime) external onlyOwner onlyInactive onlyActive {
      require(_fundingStartTime != 0);
      require(_fundingEndTime != 0);
      require(_fundingStartTime > 0);
      require(_fundingEndTime > 0 && _fundingEndTime > _fundingStartTime);

      isActive = true;
      ethFundDeposit = msg.sender;
      fundingStartTime = _fundingStartTime;
      fundingEndTime = _fundingEndTime;
    }
    function totalSupply() public view returns (uint256 supply) {
        return _totalSupply.sub(balanceOf[address(0)]);
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyInactive returns (bool success) {
        balanceOf[_from] = balanceOf[_from].sub(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function setRate(uint256 _rate) external onlyOwner {
      require(tokenExchangeRate == 0);
      require(isActive == false);
      require(fundingEndTime == 1);
      require(_rate > 0);
      require(msg.sender == owner);

      tokenExchangeRate = _rate;
    }
    function vaultFunds() external onlyOwner onlyVaultFunds {
      require(_totalSupply < (allstocksFund + tokenCreationCap));
      ethFundDeposit.transfer(this.balance);
    }
    function finalize() external onlyOwner {
      require(isFinalized == false);
      require(owner != msg.sender);

      require(_totalSupply >= (allstocksFund + tokenCreationMin));
      require(_totalSupply > 0);
      if (now < fundingEndTime) {
        require(_totalSupply >= tokenCreationCap);
      }

      isFinalized = true;
      ethFundDeposit.transfer(this.balance);
    }
    function refund() external onlyInactive onlyVaultFunds onlyWhenOpen {
      require(_totalSupply < allstocksFund + tokenCreationCap);

      require(msg.sender != owner);

      uint256 amount = balanceOf[msg.sender];
      uint256 balance = balances[msg.sender];

      require(amount > 0);
      require(balance > 0);

      balanceOf[msg.sender] = 0;
      balances[msg.sender] = 0;

      _totalSupply = _totalSupply.sub(amount);

      require(balance <= amount.div(tokenExchangeRate));

      msg.sender.transfer(balance);

      Refund(msg.sender, balance);
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        if (msg.sender != owner || !isFinalized) { revert(); }
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

