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

contract BuyableToken {
    using SafeMath for uint256;
    string public constant name = "Buyable Token";
    string public constant symbol = "BT";
    uint8 public constant decimals = 18;
    uint256 public constant INITIAL_SUPPLY = 100000000 * (10 ** uint256(decimals));
    uint256 public totalSupply = INITIAL_SUPPLY;
    uint256 public buyabletoken = INITIAL_SUPPLY;
    address public owner;
    uint256 public constant RATE = 1000;
    mapping(address => uint256) balances;
    mapping(address => mapping(address=>uint)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _amount)public returns(bool){
        allowed[msg.sender][_spender] = _amount;
        Approval(msg.sender,_spender,_amount);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _amount)public returns(bool){
    require(allowed[_from][msg.sender] >= _amount && balances[_from] >= _amount && _amount > 0 );
    balances[_from] = balances[_from].sub(_amount);
    balances[_to] = balances[_to].add(_amount);
    allowed[_from][msg.sender]=allowed[_from][msg.sender].sub(_amount);
    Transfer(_from,_to,_amount);
    return true;
    }
    function balanceOf(address _owner)public view returns (uint256){
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value)public returns(bool){
    require(balances[msg.sender] >= _value && _value > 0 );
    balances[msg.sender] = balances[msg.sender].sub(_value);
    balances[_to] = balances[_to].add(_value);
    Transfer(msg.sender,_to,_value);
    return true;
    }
    function buyTokens() payable public{
        require(msg.value > 0);
        require(now>buyabletoken && now<buyabletoken+1 days || now>buyabletoken+1 days&&now<buyabletoken+2 days || now>buyabletoken+2 days&&now<buyabletoken+3 days);

        uint256 tokens= msg.value.mul(RATE);
        require(tokens < buyabletoken);
        balances[msg.sender] = balances[msg.sender].add(tokens);
        balances[owner] = balances[owner].sub(tokens);
        buyabletoken = buyabletoken.sub(tokens);
        owner.transfer(msg.value);
    }
    function allowance(address _owner, address _spender)public view returns (uint256){
        return allowed[_owner][_spender];
    }
    function setPrice(address beneficiary, uint256 weiAmount) payable public{
        uint256 tokens = weiAmount.mul(RATE);
        require(tokens < buyabletoken);
        balances[beneficiary] = balances[beneficiary].add(tokens);
        balances[owner] = balances[owner].sub(tokens);
        buyabletoken = buyabletoken.sub(tokens);
        owner.transfer(weiAmount);
    }
}
