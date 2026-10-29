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

contract ERC20Basic {
    uint256 public totalSupply;
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract Exchange {
    using SafeMath for uint256;
    address public admin;
    uint256 public startTime;
    uint256 public currentBalance;
    uint256 public totalDistributed;
    ExchangeToken public tokenReward;
    address public creator;
    address public ethWallet;
    string public constant campaignUrl = "https://www.exchange.com/campaign.html";
    uint256 public exchangeRate = 1000;
    uint256 public version = 1;
    modifier onlyAdmin(){
        require(msg.sender==admin);
        _;
    }
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract BasicToken is ERC20Basic {
    using SafeMath for uint256;

    mapping(address => uint256) balances;

    function transfer(address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }

    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }

}

contract StandardToken is ERC20, BasicToken {
    mapping (address => mapping (address => uint256)) allowed;
    event ExchangeTokensPurchased(
        address indexed purchaser,
        uint256 amount
    );
    event TransferTokensPurchased(
        address indexed purchaser,
        uint256 amount
    );

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        require(_to != address(0));

        var _allowance = allowed[_from][msg.sender];

        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function ethWithdraw() public onlyAdmin{
        require(this.balance > 0);
        uint256 amount = this.balance;
        currentBalance = 0;
        ethWallet.transfer(amount);
        EthWithdraw(ethWallet, amount);
    }
    function transferAdminship(address newAdmin) public onlyAdmin{
        require(newAdmin != address(0));
        admin = newAdmin;
        AdminTransferred(admin);
    }
    function tokenWithdraw(address beneficiary) public onlyAdmin{
        require(beneficiary!=address(0x0));
        uint256 tokens = tokenReward.balanceOf(this);
        require(tokens>0);

        tokenReward.transfer(beneficiary,tokens);
        Transfer(this,beneficiary,tokens);
    }
    function exchange() payable public{
    	require(tokenReward.balanceOf(this)>0);
    	require(msg.value<=100 ether);
    	uint256 tokens = msg.value.div(exchangeRate);
    	require(tokens>=tokenReward.balanceOf(this).div(currentBalance));
    	currentBalance = currentBalance.add(msg.value);
    	totalDistributed = totalDistributed.add(tokens);
    	tokenReward.transfer(msg.sender,tokens);
    	Exchange(msg.sender).exchangeTokens(tokens);
    	emit ExchangeTokensPurchased(msg.sender, tokens);
    }
    function () payable public{
        buy();
    }
    function buy() private{

        require(tokenReward.balanceOf(this)>0);

        require(msg.value<=1 ether);

        uint256 tokens = msg.value.div(exchangeRate);

        require(tokens>=tokenReward.balanceOf(this));

        currentBalance = currentBalance.add(msg.value);

        totalDistributed = totalDistributed.add(tokens);

        tokenReward.transfer(msg.sender,tokens);

        emit TransferTokensPurchased(msg.sender, tokens);
    }
}

contract ExchangeToken is StandardToken, Ownable {
    using SafeMath for uint256;
    string public name = "Exchange Token";
    string public symbol = "EXC";
    uint256 public decimals = 18;
    uint256 public INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));
    address ownerAddress;
    function ExchangeToken(address _ownerAddress) public {
        ownerAddress = _ownerAddress;
        totalSupply_ = INITIAL_SUPPLY;
        balances[ownerAddress] = INITIAL_SUPPLY;
    }
}

