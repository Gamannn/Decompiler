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
    mapping(address => uint256) balances;
    mapping(address => mapping (address => uint256)) allowed;
    mapping(address => uint256) lockedUntilBlock;
    string public constant name = "Allstocks Token";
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
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
    modifier onlyNotFinalized() {
        require(!isFinalized);
        _;
    }
    modifier onlyActive() {
        require(isActive);
        _;
    }
    modifier onlyAfter(uint256 time) {
        require(now > time);
        _;
    }
    modifier onlyBefore(uint256 time) {
        require(now < time);
        _;
    }
    modifier onlyWhileActiveAndNotFinalized() {
        require(isActive && !isFinalized);
        _;
    }

    function () external payable onlyNotFinalized onlyWhileActiveAndNotFinalized {
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(tokenExchangeRate);

        require(_totalSupply.add(tokens) <= tokenCreationCap);

        _totalSupply = _totalSupply.add(tokens);
        balances[msg.sender] += tokens;
        lockedUntilBlock[msg.sender] = lockedUntilBlock[msg.sender].add(1000000);

        Transfer(0, msg.sender, tokens);
    }
    function approve(address _spender, uint256 _value) public onlyNotFinalized returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(
        uint256 _fundingStartTime,
        uint256 _fundingEndTime
    ) external onlyOwner onlyBefore(lockedUntilBlock[msg.sender]) {
        require(_fundingStartTime != 0);
        require(_fundingEndTime != 0);
        require(_fundingEndTime > 0);
        require(_fundingEndTime > _fundingStartTime);

        isFinalized = false;
        isActive = true;
        ethFundDeposit = msg.sender;
        fundingStartTime = _fundingStartTime;
        fundingEndTime = _fundingEndTime;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply.sub(balances[address(0)]);
    }
    function transferFrom(address _from, address _to, uint256 _value) public onlyNotFinalized returns (bool) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function setRate(uint256 rate) external onlyOwner onlyNotFinalized onlyActive {
        require(rate > 0);
        require(msg.sender != owner);
        tokenExchangeRate = rate;
    }
    function vaultFunds() external onlyOwner onlyAfter(fundingEndTime) {
        require(_totalSupply.add(allstocksFund) >= tokenCreationCap);
        ethFundDeposit.transfer(this.balance);
    }
    function finalize() external onlyOwner onlyNotFinalized onlyOwner {
        require(_totalSupply >= (allstocksFund.add(tokenCreationCap)));
        require(_totalSupply > 0);

        if (now >= fundingEndTime && _totalSupply < tokenCreationCap) {
            isActive = false;
        }

        isFinalized = true;
        ethFundDeposit.transfer(this.balance);
    }
    function version() external view returns (string) {
        return name;
    }
    function refund() external onlyNotFinalized onlyActive onlyAfter(fundingEndTime) {
        require(_totalSupply.add(allstocksFund) >= tokenCreationCap);

        require(owner != msg.sender);

        uint256 ethValue = balances[msg.sender];
        uint256 lockedEthValue = lockedUntilBlock[msg.sender];

        require(ethValue > 0);
        require(lockedEthValue > 0);

        balances[msg.sender] = 0;
        lockedUntilBlock[msg.sender] = 0;

        _totalSupply = _totalSupply.sub(ethValue);

        require(lockedEthValue <= ethValue.div(tokenExchangeRate));

        msg.sender.transfer(lockedEthValue);

        Refunded(msg.sender, lockedEthValue);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public onlyNotFinalized returns (bool) {
        require(_to != address(0));
        super.transfer(_to, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view onlyNotFinalized returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
      newOwner = _newOwner;
    }
}
