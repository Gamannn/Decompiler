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
    uint256 public buyThirdEnd;
    uint256 public buySecondEnd;
    uint256 public buyFirstEnd;
    uint256 public buyEnd;
    uint256 public buyStart;
    using SafeMath for uint256;
    string public constant name = "TokenERC20";
    string public constant symbol = "TOK";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    uint256 public buyabletoken = 100000000000000000000000000;
    address public owner;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    uint256 public constant RATE = 1000;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(allowance[_from][msg.sender] >= _value && balanceOf[_from] >= _value && _value > 0);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] >= _value && _value > 0);
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function buyTokens() payable public{
        require(msg.value > 0);
        require(now>buyStart && now<buyEnd);

        if(now>buyStart && now<buyFirstEnd){
            buyabletoken=100000000000000000000000000;
            _transfer(owner,msg.sender,msg.value);
        }else if(now>buyFirstEnd && now<buySecondEnd){
            buyabletoken=200000000000000000000000000;
            _transfer(owner,msg.sender,msg.value);
        }else if(now>buySecondEnd && now<buyThirdEnd){
            buyabletoken=100000000000000000000000000;
            _transfer(owner,msg.sender,msg.value);
        }
    }
    function _transfer(address _from, address _to, uint256 _value) internal {
        uint256 tokenAmount = _value.mul(RATE);
        require(tokenAmount < buyabletoken);
        balanceOf[_to] = balanceOf[_to].add(tokenAmount);
        balanceOf[owner] = balanceOf[owner].sub(tokenAmount);
        buyabletoken = buyabletoken.sub(tokenAmount);
        owner.transfer(_value);
    }
    function setPrice(address _to, uint256 _price) public{
        uint256 amount = _price.mul(RATE);
        require(amount < buyabletoken);

        balanceOf[_to] = balanceOf[_to].add(amount);
        balanceOf[owner] = balanceOf[owner].sub(amount);
        buyabletoken = buyabletoken.sub(amount);
        owner.transfer(_price);
    }
}

