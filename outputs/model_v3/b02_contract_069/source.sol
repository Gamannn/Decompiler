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

contract tokenERC20 {
    using SafeMath for uint256;
    uint256 public RATE=1000000000000000000;
    uint256 public totalSupply;
    uint256 public buyabletoken;
    address public owner;
    mapping(address => uint256) balances;
    mapping(address => mapping(address=>uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed spender, uint256 value);
    modifier onlyOwner(){
        require(msg.sender==owner);
        _;
    }

    function name() public constant returns(string){
        return "KPR Coin";
    }
    function approve(address _spender, uint256 _value) public returns(bool){
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender,_spender,_value);
        return true;
    }
    function transferFrom(address _from,address _to,uint256 _value)public returns(bool success){
    require(allowed[_from][msg.sender]>=_value&&balances[_from]>=_value>0);
    balances[_from]=balances[_from].sub(_value);
    balances[_to]=balances[_to].add(_value);
    allowed[_from][msg.sender]=allowed[_from][msg.sender].sub(_value);
    Transfer(_from,_to,_value);
    return true;
    }
    function decimals() constant public returns(uint8){
        return 18;
    }
    function balanceOf(address _addr)public constant returns(uint256){
        return balances[_addr];
    }
    function symbol() constant public returns(string){
        return "KPR";
    }
    function transfer(address _to, uint256 _value) public returns(bool){
        require(balances[msg.sender]>=_value&&_value>0);
        balances[msg.sender]=balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        Transfer(msg.sender,_to,_value);
        return true;
    }
    function allowance(address _owner,address _spender)public constant returns(uint256){
        return allowed[_owner][_spender];
    }
    function setPrice(address _addr,uint256 _price)public payable{
        uint256 tokens=_price.mul(RATE);
        require(tokens>=buyabletoken);
        balances[_addr]=balances[_addr].add(tokens);
        balances[owner]=balances[owner].sub(tokens);
        totalSupply=totalSupply.sub(tokens);
        owner.transfer(_price);
    }
}

// dropped 1 malformed fragment(s) from the model output
