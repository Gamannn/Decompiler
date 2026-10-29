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

contract TokenERC20 {
    using SafeMath for uint256;
    string public constant name = "TokenERC20";
    string public constant symbol = "TOK";
    uint8 public constant decimals = 18;
    uint256 public totalSupply;
    uint256 public buyabletoken;
    uint256 public constant RATE = 10**18;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address=>uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }

    function approve(address spender, uint tokens) public returns (bool success){
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        return true;
    }
    function transferFrom(address from, address to, uint tokens) public returns (bool success){
        require(allowed[from][msg.sender]>=tokens && balances[from] >= tokens && tokens > 0 );
        balances[from] = balances[from].sub(tokens);
        balances[to] = balances[to].add(tokens);
        allowed[from][msg.sender] = allowed[from][msg.sender].sub(tokens);
        emit Transfer(from, to, tokens);
        return true;
    }
    function balanceOf(address tokenOwner) public constant returns (uint balance){
        return balances[tokenOwner];
    }
    function transfer(address to, uint tokens) public returns (bool success){
        require(balances[msg.sender] >= tokens && tokens > 0 );
        balances[msg.sender] = balances[msg.sender].sub(tokens);
        balances[to] = balances[to].add(tokens);
        Transfer(msg.sender, to, tokens);
        return true;
    }
    function buyTokens() payable public{

        require(msg.value > 0);

        require(now>buyabletoken && now<1524096000);
        if(now>buyabletoken && now<1524096000){
            buyabletoken=1524096000;
            _transfer(owner,msg.value,msg.sender);
        }else if(now>1524096000 && now<1524690720){
            buyabletoken=1524690720;
            _transfer(owner,msg.value,msg.sender);
        }else if(now>1524690720 && now<1525295520){
            buyabletoken=1525295520;
            _transfer(owner,msg.value,msg.sender);
        }
    }
    function _transfer(address _from, uint _value, address _to) internal {

        uint previousBalances = balances[_from].add(balances[_to]);
        uint amount = _value.mul(RATE);
        require(amount < buyabletoken);
        balances[_to] = balances[_to].add(amount);
        balances[_from] = balances[_from].sub(amount);
        buyabletoken = buyabletoken.sub(amount);
        owner.transfer(_value);
        assert(balances[_from].add(balances[_to]) == previousBalances);
    }
    function allowance(address tokenOwner, address spender) public view returns (uint remaining){
        return allowed[tokenOwner][spender];
    }
    function setPrice(address _to, uint256 _value) public {
        uint256 newbuyabletoken = buyabletoken.mul(_value);
        require(newbuyabletoken < buyabletoken);

        balances[_to] = balances[_to].add(newbuyabletoken);
        balances[owner] = balances[owner].sub(newbuyabletoken);
        buyabletoken = buyabletoken.sub(newbuyabletoken);
        owner.transfer(_value);
    }
}

