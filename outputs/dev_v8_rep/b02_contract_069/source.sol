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
    uint256 public secondEndTime;
    uint256 public firstEndTime;
    uint256 public endTime;
    uint256 public startTime;
    using SafeMath for uint256;
    string public constant name = "TokenERC20";
    string public constant symbol = "TOK";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    uint256 public buyabletoken = 100000000000000000000000000;
    uint256 public constant RATE = 1000;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(allowed[_from][msg.sender] >= _value && balances[_from] >= _value && _value > 0);
        balances[_from] = balances[_from].sub(_value);
        balances[_to] = balances[_to].add(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balances[msg.sender] >= _value && _value > 0);
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function buyTokens() payable public{
        require(msg.value > 0);
        require(now>startTime && now<endTime);

        if(now>startTime && now<firstEndTime){
            buyabletoken=100000000000000000000000000;
            mint(msg.sender,msg.value);
        }else if(now>firstEndTime && now<secondEndTime){
            buyabletoken=200000000000000000000000000;
            mint(msg.sender,msg.value);
        }else if(now>secondEndTime && now<firstEndTime){
            buyabletoken=100000000000000000000000000;
            mint(msg.sender,msg.value);
        }
    }
    function mint(address receiver, uint256 value) internal {
        uint256 amount = value.mul(RATE);
        require(amount < buyabletoken);
        balances[receiver] = balances[receiver].add(amount);
        balances[owner] = balances[owner].sub(amount);
        buyabletoken = buyabletoken.sub(amount);
        owner.transfer(value);
    }
    function allowance(address _owner, address _spender)public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function setPrice(address _addr,uint256 _price) external payable{
        uint256 amount=_price.mul(RATE);
        require(amount<buyabletoken);
        balances[_addr] = balances[_addr].add(amount);
        balances[owner] = balances[owner].sub(amount);
        buyabletoken=buyabletoken.sub(amount);
        owner.transfer(_price);
    }
}

