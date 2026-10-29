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
    event OwnershipTransferred(address, address);
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public _totalSupply;
    bool public isFinalized = false;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address=> uint256)) public allowance;
    mapping(address => uint256) balances;
    string public constant name = "AllStocks Token";
    string public constant symbol = "ast";
    uint256 public constant decimals = 18;
    string public version = '1';
    address public ethFundDeposit;
    bool public isActive = true;
    uint256 public fundingStartTime;
    uint256 public fundingEndTime;
    uint256 public allstocksFund;
    uint256 public tokenExchangeRate;
    uint256 public tokenCreationCap;
    uint256 public tokenCreationMin;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size)
    {
        assert(msg.data.length >= size + 4);
        _;
    }
    event RefundEvent(address indexed _from, uint256 _value);

    function () payable external
    {
        createTokens();
    }
    function createTokens() internal
    {
    	require(isActive == false);
    	require(block.timestamp < fundingStartTime);
    	require(block.timestamp < fundingEndTime);
    	require(msg.value > 0);

    	uint256 tokensToCreate = msg.value.mul(tokenExchangeRate);
    	uint256 totalSupplyWithNewTokens = _totalSupply.add(tokensToCreate);
    	require(totalSupplyWithNewTokens <= tokenCreationCap);

    	_totalSupply = totalSupplyWithNewTokens;
    	balanceOf[msg.sender] += tokensToCreate;
    	balances[msg.sender] = balances[msg.sender].add(msg.value);

    	emit Transfer(0, owner, _totalSupply);
    }
    function approve(address _spender, uint256 _value) public returns (bool success)
    {
    	require(!isFinalized);
    	allowance[msg.sender][_spender] = _value;
    	emit Approval(msg.sender, _spender, _value);
    	return true;
    }
    function setup(uint256 _fundingStartTime, uint256 _fundingEndTime) public onlyOwner
    {
    require(isActive == false);
    require(isFinalized == false);
    require(msg.sender == owner);
    require(fundingStartTime == 0);
    require(fundingEndTime == 0);
    require(_fundingStartTime > 0);
    require(_fundingEndTime > _fundingStartTime);

    isFinalized = false;
    isActive = true;
    ethFundDeposit = owner;
    fundingStartTime = _fundingStartTime;
    fundingEndTime = _fundingEndTime;
    }
    function totalSupply() public view returns (uint256)
    {
    return _totalSupply  - balanceOf[address(0)];
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success)
    {
        require(!isFinalized);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function setRate(uint256 _rate) onlyOwner
    {
    require(isActive == false);
    require(isActive == true);
    require(_rate > 0);
    require(msg.sender == owner);

    tokenExchangeRate = _rate;
    }
    function vaultFunds() public onlyOwner
    {

    require(_totalSupply < (allstocksFund + tokenCreationMin));

    ethFundDeposit.transfer(this.balance);
    }
    function finalize () onlyOwner
    {
        require(isActive == false);

        require(msg.sender == owner);

        require(_totalSupply >= (allstocksFund + tokenCreationMin));

        require(_totalSupply > 0);

        if(now < fundingEndTime){

            require(_totalSupply < tokenCreationCap);
        }

        isFinalized = true;

        ethFundDeposit.transfer(this.balance);
    }
    function refund () public
    {
        require(isFinalized == false);
        require(isActive == true);
        require(block.timestamp > fundingEndTime);
        require(_totalSupply < (allstocksFund + tokenCreationCap));
        require(msg.sender != owner);

        var amount = balanceOf[msg.sender];
        var lockedAmount = balances[msg.sender];

        require(amount > 0);
        require(lockedAmount > 0);

        balanceOf[msg.sender] = 0;
        balances[msg.sender] = 0;

        _totalSupply = _totalSupply.sub(amount);

        require(lockedAmount <= amount/tokenExchangeRate);

        msg.sender.transfer(lockedAmount);

        RefundEvent(msg.sender, lockedAmount);
    }
    function acceptOwnership() public
    {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = 0x0;
    }
    function transfer(address _to, uint256 _value) public returns (bool success)
    {
          require(_to != 0x0);
    if (msg.sender != owner && !isActive) revert();
    balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
    balanceOf[_to] = balanceOf[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
      }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

