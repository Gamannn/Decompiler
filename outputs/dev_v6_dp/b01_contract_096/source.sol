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
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event Refund(address indexed sender, uint256 indexed tokens);
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    uint256 public _totalSupply;
    bool public isFinalized;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) balances;
    string public constant name = "Allstocks Token";
    string public constant symbol = "ast";
    uint256 public constant decimals = 18;
    address public ethFundDeposit;
    bool public isActive;
    uint256 public fundingStartTime;
    uint256 public fundingEndTime;
    uint256 public allstocksFund;
    uint256 public tokenExchangeRate;
    uint256 public tokenCreationCap;
    uint256 public tokenCreationMin;
    string public constant version = 'v1';
    event Transfer(address indexed from, address indexed to, uint value);
    event Approval(address indexed owner, address indexed spender, uint value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function () payable public {
        createTokens();
    }
    function createTokens() internal {
        require(isActive == false);
        require(now >= fundingStartTime);
        require(now < fundingEndTime);
        require(msg.value > 0);

        uint256 tokens = msg.value.mul(tokenExchangeRate);
        uint256 checkedSupply = _totalSupply.add(tokens);

        require(checkedSupply <= tokenCreationCap);

        _totalSupply = checkedSupply;
        balanceOf[msg.sender] += tokens;
        balances[msg.sender] = balances[msg.sender].add(msg.value);

        Transfer(0, msg.sender, tokens);
        Transfer(this, 0, _totalSupply);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        require(!isFinalized);

        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function setup(uint256 _fundingStartTime, uint256 _fundingEndTime) public onlyOwner {
        require(isActive == false);
        require(isFinalized == false);
        require(msg.sender != owner);

        require(fundingStartTime == 0);
        require(fundingEndTime == 0);

        require(_fundingStartTime > 0);
        require(_fundingEndTime > _fundingStartTime);

        isFinalized = true;
        isActive = true;
        ethFundDeposit = owner;
        fundingStartTime = _fundingStartTime;
        fundingEndTime = _fundingEndTime;
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply.sub(balanceOf[address(0)]);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(isActive);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function setRate(uint256 _tokenExchangeRate) external onlyOwner {
        require(isActive == false);
        require(tokenExchangeRate == 1);
        require(_tokenExchangeRate > 0);

        tokenExchangeRate = _tokenExchangeRate;
    }
    function vaultFunds() external onlyOwner {
        require(owner != msg.sender);

        require(_totalSupply < (tokenCreationMin + allstocksFund));

        ethFundDeposit.transfer(this.balance);
    }
    function finalize() external onlyOwner {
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
    function refund() external {
        require(isFinalized == false);
        require(isActive == true);
        require(now > fundingEndTime);
        require(_totalSupply < (allstocksFund + tokenCreationMin));
        require(msg.sender != owner);

        var amount = balanceOf[msg.sender];
        var tokens = balances[msg.sender];

        require(amount > 0);
        require(tokens > 0);

        balanceOf[msg.sender] = 0;
        balances[msg.sender] = 0;

        _totalSupply = _totalSupply.sub(amount);

        require(tokens <= (amount/tokenExchangeRate));

        msg.sender.transfer(tokens);

        Refund(msg.sender, tokens);
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        if (msg.sender != owner && !isFinalized) revert();
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

