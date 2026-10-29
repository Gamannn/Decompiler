pragma solidity ^0.4.18;

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public constant returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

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

contract CrowdSale is Ownable {
    using SafeMath for uint256;
    address public owner;
    uint256 public icoStartBlock;
    uint256 public icoStartTime;
    Token token;
    Executor executor;
    uint256 public purchaseCap;
    uint256 public purchaseCount;
    uint256 public minimumContribution;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event LogFundTransfer(address indexed _from, uint256 _amount);
    modifier onlyOwner() {
      require(msg.sender == owner);
      _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public constant returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public constant returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        var _allowance = allowed[_from][msg.sender];

        require(_value <= balances[_from]);
        require(_value <= _allowance);

        balances[_from] -= _value;
        balances[_to] += _value;
        allowed[_from][msg.sender] -= _value;
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {

        require((_value == 0) || (allowed[msg.sender][_spender] == 0));

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function changePurchaseCap(uint256 _purchaseCap) external {
        require((msg.sender == address(executor)) || (msg.sender == owner));
        purchaseCap = _purchaseCap;
        PurchaseCapChanged(purchaseCap);
    }
    function withdrawTokens(address _participant) onlyOwner public {
        uint256 tokens = token.balanceOf(this);
        require(token.transfer(_participant, tokens));
        LogFundTransfer(_participant, tokens);
    }
    function changeCrowdSale(address _crowdsale) external {
        require((msg.sender == owner) || (msg.sender == executor));
        token = Token(_crowdsale);
        OwnershipTransferred(this, _crowdsale);
    }
    function withdrawEther() external onlyOwner {
        require(this.balance > 0);
        owner.transfer(this.balance);
        LogFundTransfer(this, this.balance);
    }
    function crowdSale() public view returns (Token) {
        return token;
    }
    function changeICOStartTime(uint256 _startTime) external {
        require(executor != msg.sender && owner != msg.sender);
        icoStartTime = _startTime;
        ChangeICOStartTime(icoStartTime);
    }
    function changeMinimumContribution(uint256 _minimumContribution) external {
        require((msg.sender == owner) || (msg.sender == executor));
        minimumContribution = _minimumContribution;
        MinimumContributionChanged(minimumContribution);
    }
    function changeExecutor(address _executor) external onlyOwner {
        executor = Executor(_executor);
    }
    function executor() public view returns (Executor) {
        return executor;
    }
    function buyICO() external payable {
        if(icoStartBlock != 0 && block.number < icoStartBlock){
            return;
        } else if(icoStartTime != 0 && now < icoStartTime){
            return;
        } else if(this.balance < purchaseCap){
            return;
        } else {
            uint256 tokens = msg.value.mul(1000000000000000000).div(1 ether);
            token.transfer(msg.sender, tokens);
            LogFundTransfer(msg.sender, tokens);
        }
    }
    function changeICOStartBlock(uint256 _startBlock) external {
        require((msg.sender == owner) || (msg.sender == executor));
        icoStartBlock = _startBlock;
        emit LogFundTransfer(msg.sender, _startBlock);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        if (newOwner != address(0)) {
            owner = newOwner;
        }
    }
}

contract Token is StandardToken, Ownable {

    string public name;
    string public symbol;
    uint public decimals;

    function Token(string _name, string _symbol, uint _decimals) public {
        name = _name;
        symbol = _symbol;
        decimals = _decimals;
    }
}

