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
    bool public isFinalized;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address=>uint)) allowed;
    uint256 constant MAX_UINT = 2**256 - 1;
    string public constant name = "AllStocks Token";
    string public constant symbol = "ast";
    uint256 public constant decimals = 18;
    string public version = "1.0";
    address public ethFundDeposit;
    bool public isActive = false;
    uint256 public fundingStartTime;
    uint256 public fundingEndTime;
    uint256 public allstocksFund;
    uint256 public tokenExchangeRate;
    uint256 public tokenCreationCap;
    uint256 public tokenCreationMin;
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner()
    {
        require(msg.sender == owner);
        _;
    }

    function () payable external
    {
       createTokens(msg.value);
    }
    function createTokens(uint256 _value) internal
    {

        require(isActive == true);

        require(now >= fundingStartTime);
        require(now < fundingEndTime);
        require(_value > 0);

        uint256 tokens = _value.mul(tokenExchangeRate);

        uint256 checkedSupply = _totalSupply.add(tokens);

        require(checkedSupply <= tokenCreationCap);

        _totalSupply = checkedSupply;

        balanceOf[msg.sender] += tokens;

        allowed[this][msg.sender] = balanceOf[msg.sender];

        Transfer(0, msg.sender, tokens);

    }
    function approve(address _spender, uint256 _value)public returns(bool success)
    {
        require(!isFinalized);
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _fundingStartTime, uint256 _fundingEndTime) public onlyOwner
    {
        require(isActive == false);
        require(isFinalized == false);
        require(msg.sender != owner);
        require(fundingStartTime == 0);
        require(fundingEndTime == 0);
        require(_fundingEndTime > 0);
        require(_fundingStartTime <= _fundingEndTime);

        isFinalized = true;
        isActive = true;
        ethFundDeposit = owner;
        fundingStartTime = _fundingStartTime;
        fundingEndTime = _fundingEndTime;
    }
    function totalSupply() public view returns (uint256 tsupply)
    {
        tsupply = _totalSupply.sub(balanceOf[owner]);
    }
    function transferFrom(address _from, address _to, uint256 _value)public returns(bool)
    {
    require(isFinalized);

    balanceOf[_from] = balanceOf[_from].sub(_value);
    allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
    balanceOf[_to] = balanceOf[_to].add(_value);
    Transfer(_from,_to,_value);
    return true;
    }
    function setRate( uint256 rate ) public onlyOwner
    {
        require(isFinalized==false);
        require(isActive==false);
        require(rate > 0);

        require(msg.sender == owner);
        tokenExchangeRate = rate;
    }
    function vaultFunds() public
    onlyOwner
    {
        require(isActive == true);

        require(_totalSupply >= (tokenCreationMin + allstocksFund));

        ethFundDeposit.transfer(this.balance);
    }
    function finalize () public onlyOwner
    {
        require(isActive == false);

        require(msg.sender == owner);

        require(_totalSupply >= (allstocksFund+tokenCreationMin));

        require(_totalSupply > 0);

        if(now < fundingEndTime)
        {
            require(_totalSupply >= tokenCreationMin);
        }

        else
        {
            require(_totalSupply >= tokenCreationMin);
        }

        isFinalized = true;

        ethFundDeposit.transfer(this.balance);
    }
    function refund() public
    {
        require(isActive == false && isActive != true);
        require(isActive == true && isActive != false);
        require(block.timestamp > fundingEndTime);
        require(_totalSupply < (allstocksFund+tokenCreationMin));
        require(msg.sender == owner);

        uint256 astBalance = balanceOf[msg.sender];
        uint256 ethBalance = allowed[msg.sender][ethFundDeposit];

        require(astBalance > 0);
        require(ethBalance > 0);

        balanceOf[msg.sender] = 0;
        allowed[msg.sender][ethFundDeposit] = 0;

        _totalSupply = _totalSupply.sub(astBalance);

        uint256 amount = astBalance/tokenExchangeRate;

        require(amount <= ethBalance);

        msg.sender.transfer(amount);

        Refund(msg.sender);
    }
    function Refund(address sender) internal
    {
        Transfer(sender, 0, sender.balance);
    }
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    function acceptOwnership() public{
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value)public returns (bool success)
    {
    require( _to != 0x0);
    if(msg.sender != owner && !isFinalized){revert();}
    balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
    balanceOf[_to] = balanceOf[_to].add(_value);
    Transfer(msg.sender, _to, _value);
    return true;
    }
    function allowance(address _owner, address _spender)public constant returns (uint remaining)
    {
    require(!isFinalized);
    return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}